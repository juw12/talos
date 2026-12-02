import json

from talos import llm
from talos.fake import say
from tests.base import Case


class LlmTest(Case):
    def test_text_protocol_fallback(self):
        block = "<tool>" + json.dumps({"name": "write", "arguments": {"filePath": "note.txt", "content": "hi\n"}}) + "</tool>"
        runner, model, _ = self.agent([say("I will write it. " + block), say("Written.")],
                                      model_options={"native_tools": False}, proof="off")
        result = runner.run("write a note")
        self.assertEqual(result.text, "Written.")
        self.assertEqual((self.work / "note.txt").read_text(encoding="utf-8"), "hi\n")
        self.assertIn("tools", model.requests[0])            # tried the normal way first
        self.assertNotIn("tools", model.requests[1])         # then switched to the text protocol
        self.assertIn("<tool>", model.requests[1]["messages"][0]["content"])

    def test_a_fenced_call_from_a_text_only_model_is_carried_out(self):
        # gemma3:1b on the ASUS, 2026-11-23: the call came in a ```tool fence with a stray </tool>, never
        # with <tool>, so it was not even looked at and the run ended with nothing written
        call = json.dumps({"name": "write", "arguments": {"filePath": "hello.py", "content": "x = 1\n"}})
        runner, model, _ = self.agent([say("Writing it.\n```tool\n" + call + "</tool>\n```"), say("Written.")],
                                      model_options={"native_tools": False}, proof="off")
        result = runner.run("write hello.py")
        self.assertEqual(result.text, "Written.")
        self.assertEqual((self.work / "hello.py").read_text(encoding="utf-8"), "x = 1\n")

    def test_parse_text_calls(self):
        text, calls = llm.parse_text_calls('ok <tool>{"name": "read", "arguments": {"filePath": "a"}}</tool> <tool>{broken</tool>')
        self.assertEqual([item["name"] for item in calls], ["read"])
        self.assertNotIn("<tool>{\"name\"", text)

        # the other ways models write a call: a fence, Hermes-style tags, real line breaks in a string
        fenced = 'Sure.\n```tool\n{"name": "write", "arguments": {"filePath": "a.py", "content": "x = 1\nprint(x)\n"}}\n```'
        text, calls = llm.parse_text_calls(fenced)
        self.assertEqual((text, calls[0]["name"], calls[0]["arguments"]["content"]), ("Sure.", "write", "x = 1\nprint(x)\n"))
        text, calls = llm.parse_text_calls('<tool_call>{"name": "list", "arguments": {}}</tool_call>')
        self.assertEqual([item["name"] for item in calls], ["list"])
        example = 'An example file:\n```json\n{"name": "my-package", "version": "1.0"}\n```'
        self.assertEqual(llm.parse_text_calls(example), (example, []))             # plain JSON is left alone

    def test_a_fence_with_a_stray_tool_tag_is_still_a_call(self):
        # gemma3:1b on the ASUS, 2026-11-23: every round wrote the call like this and was asked again and again
        mixed = 'I will write it.\n```tool\n{"name": "write", "arguments": {"filePath": "hello.py", ' \
                '"content": "print(\\"hello from talos\\")"}}</tool>\n```'
        text, calls = llm.parse_text_calls(mixed)
        self.assertEqual(text, "I will write it.")
        self.assertEqual(calls[0]["name"], "write")
        self.assertEqual(calls[0]["arguments"]["content"], 'print("hello from talos")')
        both = '```tool_call\n<tool_call>{"name": "list", "arguments": {}}</tool_call>\n```'
        self.assertEqual([item["name"] for item in llm.parse_text_calls(both)[1]], ["list"])
        odd_label = '```toolring\n{ "name": "write", "arguments": { "filePath": "a.py", "content": "x" } }\n```'
        self.assertEqual([item["name"] for item in llm.parse_text_calls(odd_label)[1]], ["write"])
        # a broken call inside such a fence is still not taken (the model is asked again)
        broken = '```tool\n{"name": "write", "arguments": {"content": "print(\\"x\\")}}</tool>\n```'
        self.assertEqual(llm.parse_text_calls(broken)[1], [])

    def test_a_call_written_as_code_in_a_tool_fence_is_carried_out(self):
        # gemma3:12b on the ASUS, 2026-12-02: asked for hello.py, it wrote this twice and the run ended
        # with no file, because only JSON was read
        reply = 'I will create it.\n```tool\nwrite(filePath="hello.py", content="print(144)\\n")\n```'
        runner, _, _ = self.agent([say(reply), say("Written.")], model_options={"native_tools": False}, proof="off")
        result = runner.run("make a file hello.py that prints 12*12")
        self.assertEqual(result.text, "Written.")
        self.assertEqual((self.work / "hello.py").read_text(encoding="utf-8"), "print(144)\n")

    def test_only_a_plain_call_in_a_tool_fence_is_read_as_code(self):
        two = '```tool\nwrite(filePath="a.py", content="x = 1\\n")\n```\n```tool\nbash(command="python a.py", timeout=30)</tool>\n```'
        text, calls = llm.parse_text_calls(two)
        self.assertEqual(text, "")
        self.assertEqual([(item["name"], item["arguments"]) for item in calls],
                         [("write", {"filePath": "a.py", "content": "x = 1\n"}),
                          ("bash", {"command": "python a.py", "timeout": 30})])
        self.assertNotEqual(calls[0]["id"], calls[1]["id"])
        flags = llm.parse_text_calls('```tool\nedit(filePath="a.py", oldString="x", newString="y", replaceAll=true)\n```')[1]
        self.assertIs(flags[0]["arguments"]["replaceAll"], True)
        # code that is shown, a call with a value that would have to be worked out, an argument with no name,
        # something that is not a call: none of them is taken for a tool call, and nothing is ever run
        for left_alone in ('```python\nwrite(filePath="a.py", content="x")\n```',
                           '```tool\nwrite(filePath="a.py", content=open("b.py").read())\n```',
                           '```tool\nwrite("a.py", "x")\n```',
                           '```tool\nimport os\nos.remove("a.py")\n```',
                           '```tool\nwrite(**everything)\n```'):
            self.assertEqual(llm.parse_text_calls(left_alone), (left_alone, []), left_alone)
        # a JSON call next to one written as code: both are read, each once
        both = '```tool\n{"name": "list", "arguments": {}}\n```\n```tool\nread(filePath="a.py")\n```'
        self.assertEqual([item["name"] for item in llm.parse_text_calls(both)[1]], ["list", "read"])

    def test_without_streaming(self):
        runner, _, _ = self.agent([say("plain")], model_options={"stream": False})
        self.assertEqual(runner.run("hi").text, "plain")
