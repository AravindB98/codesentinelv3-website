# case: sql-parameter
# expect: safe CWE-89
# why: the request value is passed as a parameter, the SQL text is constant
import sqlite3
from flask import Flask, request

app = Flask(__name__)


@app.route("/user")
def user():
    name = request.args.get("name", "")
    db = sqlite3.connect("app.db")
    rows = db.execute("SELECT id, email FROM users WHERE name = ?", (name,)).fetchall()
    return {"rows": rows}
