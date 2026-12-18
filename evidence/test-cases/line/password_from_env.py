# case: password-from-env
# expect: safe CWE-798
# why: the password is read from the environment
import os

import psycopg2


def connect():
    return psycopg2.connect(host="db.internal", user="app", password=os.environ["DB_PASSWORD"])
