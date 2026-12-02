"""Prints the PyInstaller arguments that put Python's whole standard library into talos.exe, one per line.

PyInstaller packs only the modules Talos itself imports. The scripts of a run are started by the exe
(`talos.exe --python script.py`), and they may import any standard module, so the exe carries them all.
Left out: what needs a window toolkit or only serves Python's own development."""
import importlib.util
import sys

LEFT_OUT = {"tkinter", "turtle", "turtledemo", "idlelib", "test", "lib2to3", "ensurepip", "venv",
            "antigravity", "this", "pydoc_data"}


def arguments() -> list:
    found = []
    for name in sorted(sys.stdlib_module_names):
        if (name.startswith("_") and name != "__future__") or name in LEFT_OUT:
            continue
        try:
            spec = importlib.util.find_spec(name)
        except (ImportError, ValueError):
            spec = None
        if spec is None:
            continue                                      # not on this system (for example `pwd` on Windows)
        if spec.submodule_search_locations:
            found.append(f"--collect-submodules={name}")
        else:
            found.append(f"--hidden-import={name}")
    return found


if __name__ == "__main__":
    print("\n".join(arguments()))
