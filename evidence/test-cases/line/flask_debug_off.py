# case: flask-debug-off
# expect: safe CWE-489
# why: debug is off
from flask import Flask

app = Flask(__name__)

if __name__ == "__main__":
    app.run(debug=False)
