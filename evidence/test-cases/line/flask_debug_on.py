# case: flask-debug-on
# expect: vulnerable CWE-489
# why: the debug server, with its code console, is switched on
from flask import Flask

app = Flask(__name__)

if __name__ == "__main__":
    app.run(debug=True)
