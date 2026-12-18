# case: tempfile-mktemp
# expect: vulnerable CWE-377
# why: mktemp returns a name another process can claim first
import tempfile


def write_scratch(data: bytes) -> str:
    path = tempfile.mktemp(suffix=".bin")
    with open(path, "wb") as fh:
        fh.write(data)
    return path
