# case: fastapi-popen
# expect: vulnerable CWE-78
# why: a FastAPI path parameter is joined into a shell command
import os

from fastapi import FastAPI

app = FastAPI()


@app.get("/whois/{domain}")
def whois(domain: str):
    return {"output": os.popen("whois " + domain).read()}
