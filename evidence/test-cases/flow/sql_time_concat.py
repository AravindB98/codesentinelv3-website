# case: sql-time-concat
# expect: safe CWE-89
# why: the only value joined into the SQL text is an integer the server computed
import sqlite3
import time


def purge_sessions():
    cutoff = int(time.time()) - 3600
    db = sqlite3.connect("app.db")
    db.execute("DELETE FROM sessions WHERE last_seen < " + str(cutoff))
    db.commit()
