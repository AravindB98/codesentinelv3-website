# case: sql-format-method
# expect: vulnerable CWE-89
# why: str.format puts the request value into the SQL text
import sqlite3
from flask import Flask, request

app = Flask(__name__)


@app.route("/item")
def item():
    item_id = request.args["id"]
    sql = "SELECT name, price FROM items WHERE id = {}".format(item_id)
    return {"item": sqlite3.connect("shop.db").execute(sql).fetchone()}
