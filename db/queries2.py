# USERS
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
        is_correct BOOLEAN NOT NULL DEFAULT 0,

        FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
        FOREIGN KEY(questions_id) REFERENCES questions(id) ON DELETE CASCADE
    )
"""


# CRUD

# USERS
 
GET_USER_BY_TG_ID = 'SELECT * FROM users WHERE telegram_id = ?'

INSERT_USER = """
    INSERT INTO users (telegram_id, username)
    VALUES (?, ?)
    ON CONFLICT(telegram_id) DO UPDATE SET username = excluded.username
"""

UPDATE_USER_USERNAME = 'UPDATE users SET username = ? WHERE telegram_id = ?'

DELETE_USER = 'DELETE FROM users WHERE telegram_id = ?'

GET_ALL_QUESTIONS = 'SELECT * FROM questions'

GET_QUESTION_BY_ID = 'SELECT * FROM questions WHERE id = ?'

INSERT_QUESTION = 'INSERT INTO questions (questions_text, correct_answer) VALUES (?, ?)'


# --- RESULTS ---

INSERT_RESULT = 'INSERT INTO results (user_id, questions_id, is_correct) VALUES (?, ?, ?)'

GET_SCORE_BY_USER_ID = """
    SELECT COUNT(*) AS total,
        SUM(is_correct) AS correct
        FROM results
        WHERE user_id = ?
"""

GET_HISTORY = """
    SELECT q.questions_text AS question_text, r.is_correct
    FROM results AS r
    INNER JOIN users AS u ON u.id = r.user_id
    INNER JOIN questions AS q ON q.id = r.questions_id
    WHERE u.telegram_id = ?
    ORDER BY r.id DESC
    LIMIT 5
"""


GET_HARDEST_QUESTION = """
SELECT question_id,
       COUNT(*) AS total,
       SUM(is_correct) AS correct
FROM results
GROUP BY question_id
HAVING COUNT(*) >= 3
ORDER BY 1.0 * SUM(is_correct) / COUNT(*) ASC, total DESC
LIMIT 1
"""

GET_TOP_USERS = """
SELECT telegram_id,
       SUM(is_correct) AS correct,
       COUNT(*) AS total
FROM results
GROUP BY telegram_id
ORDER BY correct DESC, total ASC
LIMIT 3
"""
