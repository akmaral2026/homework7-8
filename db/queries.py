# QUESTIONS
# RESULTS
# USERS



# USERS
# -------- CREATE TABLES --------
CREATE_USERS_TABLE = """
    CREATE TABLE users (
        id INTEGER PRIMARY KEY,
        telegram_id INTEGER NOT NULL UNIQUE,
        username TEXT
    )
"""