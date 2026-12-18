from db.database2 import get_db
from db.queries2 import GET_HISTORY, GET_SCORE_BY_USER_ID, INSERT_RESULT

def save_result(user_id: int, question_id: int, is_correct: bool):
    conn = get_db()
    conn.execute(INSERT_RESULT, (user_id, question_id, int(is_correct)))
    conn.commit()
    conn.close()


def get_score(user_id: int):
    conn = get_db()
    row = conn.execute(GET_SCORE_BY_USER_ID, (user_id, )).fetchone()
    conn.close()
    return dict(row) if row else {'total': 0, 'correct': 0}


def get_history(telegram_id: int):
    conn = get_db()
    rows = conn.execute(GET_HISTORY, (telegram_id,)).fetchall()
    conn.close()
    return [dict(row) for row in rows]