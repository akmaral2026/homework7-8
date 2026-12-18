# QUESTIONS
# RESULTS
# USERS



# USERS
# -------- CREATE TABLES --------
CREATE_USERS_TABLE = """
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        telegram_id INTEGER NOT NULL UNIQUE,
        username TEXT
    )
"""


# QUESTIONS
CREATE_QUESTIONS_TABLE = """
    CREATE TABLE IF NOT EXISTS questions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        questions_text TEXT NOT NULL,
        correct_answer TEXT NOT NULL
    )
"""


# RESULTS
CREATE_RESULTS_TABLE = """
    CREATE TABLE IF NOT EXISTS results (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,  
        questions_id INTEGER NOT NULL,
        is_correct  BOOLEAN NOT NULL DEFAULT 0,

        FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
        FOREIGN KEY (questions_id) REFERENCES questions(id) ON DELETE CASCADE
    )
"""

# CASCADE это запрет на удаление пока есть данные

# CRUD - Create Read Update Delete

# --- USERS ---

GET_USER_BY_TG_ID = 'SELECT * FROM users WHERE telegram_id = ?'

INSERT_USER = 'INSERT INTO users (telegram_id, username) VALUES (?, ?)'

UPDATE_USER_USERNAME = ""

DELETE_USER = ""


# --- QUESTIONS ---

GET_ALL_QUESTIONS = 'SELECT * FROM questions'

GET_QUESTION_BY_ID = 'SELECT * FROM questions WHERE id = ?'

INSERT_QUESTION = 'INSERT INTO questions (question_text, correct_answer) VALUES (?, ?)'


# --- RESULTS ---

INSERT_RESULT = 'INSERT INTO results (user_id, question_id, is_correct) VALUES (?, ?, ?)'

GET_SCORE_BY_USER_ID = """
    SELECT COUNT(*) AS total,
        SUM(is_correct) AS correct
        FROM results
        WHERE user_id = ?
"""



# ---- STATS ----

GET_HISTORY = """
    SELECT q.question_text, r.is_correct
    FROM results AS r
    INNER JOIN users AS u
        ON u.id = r.user_id
    INNER JOIN questions AS q
        ON q.id = r.question_id
    WHERE u.telegram_id = ?
    ORDER BY r.id DESC
    LIMIT 5
"""