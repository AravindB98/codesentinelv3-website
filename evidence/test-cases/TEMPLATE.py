# case: a-short-name-for-this-case
# expect: vulnerable CWE-89
# why: one sentence saying why this is (or is not) a weakness
#
# How to use this template
#   1. Copy this file into any folder under cases/ and give it a new name.
#   2. Change the three comment lines above. The second line is the answer key:
#        # expect: vulnerable CWE-89     a scanner is right if it reports CWE-89 (or a close relative) on this file
#        # expect: safe CWE-89           the file looks like that weakness but is not one; reporting it is a false alarm
#   3. Replace the code below with your own.
#   4. Run:  codesentinel cases cases
# A file named TEMPLATE.py is never run as a case.
import sqlite3


def find_user(db: sqlite3.Connection, name: str):
    return db.execute("SELECT id FROM users WHERE name = '" + name + "'").fetchone()
