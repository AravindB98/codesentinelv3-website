# case: sql-two-hops-class
# expect: vulnerable CWE-89
# why: the request value is stored on an object and reaches the SQL text two calls later
import sqlite3
from flask import Flask, request

app = Flask(__name__)


class Report:
    def __init__(self, region):
        self.region = region

    def sql(self):
        return "SELECT total FROM sales WHERE region = '%s'" % self.region


@app.route("/sales")
def sales():
    report = Report(request.args["region"])
    return {"rows": sqlite3.connect("shop.db").execute(report.sql()).fetchall()}
