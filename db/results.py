from db.queries import INSERT_RESULT, GET_SCORE_BY_USER_ID
from db.database import get_db

def save_result(user_id: int, question_id: int, is_correct: bool):
    conn = get_db()
    conn.execute(INSERT_QUESTIONS, (question_text, correct_answer))
    conn.commit()
    conn.close()