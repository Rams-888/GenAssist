import subprocess
import shutil


def _launch(command):
    """Launch an application without blocking."""
    try:
        subprocess.Popen(command, shell=True)
        return True
    except Exception as e:
        print("Launch Error:", e)
        return False


def open_browser():
    return _launch("start chrome")


def open_notepad():
    return _launch("notepad.exe")


def open_calculator():
    return _launch("calc.exe")


def open_file_explorer():
    return _launch("explorer.exe")


def open_vs_code():
    code_path = shutil.which("code")

    if code_path:
        return _launch("code")

    print("VS Code not found.")
    return False