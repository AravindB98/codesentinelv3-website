# case: secret-via-subscript
# expect: vulnerable CWE-798
# why: a secret key is assigned through a subscript (a weak spot this project already admits)
from flask import Flask

app = Flask(__name__)
app.config["SECRET_KEY"] = "c0ffee-and-biscuits-7741"
