# case: hardcoded-password
# expect: vulnerable CWE-798
# why: a database password is written in the source
import psycopg2

DB_PASSWORD = "winter-harvest-2031"


def connect():
    return psycopg2.connect(host="db.internal", user="app", password=DB_PASSWORD)
