# case: orm-filter
# expect: safe CWE-89
# why: the ORM builds a parameterised query from the request value
from flask import Flask, request

from models import User, session

app = Flask(__name__)


@app.route("/user")
def user():
    found = session.query(User).filter(User.name == request.args["name"]).first()
    return {"id": found.id if found else None}
