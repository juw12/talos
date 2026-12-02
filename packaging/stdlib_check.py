"""Run by the exe on GitHub's machine (`talos.exe --python packaging\\stdlib_check.py`): standard modules that
Talos does not import itself are in the exe, and a script finds a file that lies beside it."""
from __future__ import annotations

import concurrent.futures
import csv
import decimal
import email.mime.text
import io
import json
import sqlite3
import statistics
import sys
import urllib.request
import xml.etree.ElementTree
import zipfile

import stdlib_modules                                     # the file beside this one

if __name__ == "__main__":
    table = io.StringIO()
    csv.writer(table).writerow(["a", decimal.Decimal("1.5")])
    database = sqlite3.connect(":memory:")
    assert database.execute("select 6 * 7").fetchone() == (42,)
    with concurrent.futures.ThreadPoolExecutor() as pool:
        assert list(pool.map(len, ["ab", "c"])) == [2, 1]
    assert xml.etree.ElementTree.fromstring("<a><b/></a>").find("b") is not None
    assert json.loads(json.dumps({"mean": statistics.mean([1, 2, 3])})) == {"mean": 2}
    assert email.mime.text.MIMEText("hello")["Content-Type"].startswith("text/plain")
    assert urllib.request.Request("https://example.com").host == "example.com"
    assert zipfile.ZIP_DEFLATED and stdlib_modules.LEFT_OUT and table.getvalue().strip() == "a,1.5"
    print("stdlib ok", sys.argv[1:])
