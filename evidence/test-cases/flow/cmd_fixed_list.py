# case: cmd-fixed-list
# expect: safe CWE-78
# why: a fixed argument list, no shell, no outside value
import subprocess


def disk_report():
    result = subprocess.run(["df", "-h", "/var"], capture_output=True, text=True, check=True)
    return result.stdout
