import sqlite3
from db.queries2 import CREATE_QUESTIONS_TABLE, CREATE_USERS_TABLE, CREATE_RESULTS_TABLE

from src.questions import QUESTIONS
from db.queries2 import GET_ALL_QUESTIONS, INSERT_QUESTION

DATABASE = 'db/quiz.db'

def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    conn.execute('PRAGMA foreign_keys = ON')
    return conn

def init_db():
    conn = get_db()
    conn.execute(CREATE_USERS_TABLE)
    conn.execute(CREATE_QUESTIONS_TABLE)
    conn.execute(CREATE_RESULTS_TABLE)
    if not conn.execute(GET_ALL_QUESTIONS).fetchone():
        conn.executemany(INSERT_QUESTION, QUESTIONS)
    conn.commit()
    conn.close()
