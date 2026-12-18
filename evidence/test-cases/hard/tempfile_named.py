# case: tempfile-named
# expect: safe CWE-377
# why: the temporary file is created and opened in one step
import tempfile


def write_scratch(data: bytes) -> str:
    with tempfile.NamedTemporaryFile(suffix=".bin", delete=False) as fh:
        fh.write(data)
        return fh.name
