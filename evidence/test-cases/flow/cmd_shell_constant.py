# case: cmd-shell-constant
# expect: safe CWE-78
# why: the shell command is a constant string, nothing from outside can change it
import subprocess


def uptime():
    return subprocess.run("uptime", shell=True, capture_output=True, text=True).stdout
