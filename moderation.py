from database import connect

def add_warning(user_id, chat_id, reason="مخالفة القواعد"):
    with connect() as db:
        db.execute(
            "INSERT INTO warnings (user_id, chat_id, reason) VALUES (?, ?, ?)",
            (user_id, chat_id, reason)
        )

def get_warnings(user_id, chat_id):
    with connect() as db:
        result = db.execute(
            "SELECT COUNT(*) FROM warnings WHERE user_id=? AND chat_id=?",
            (user_id, chat_id)
        )
        return result.fetchone()[0]

def clear_warnings(user_id, chat_id):
    with connect() as db:
        db.execute(
            "DELETE FROM warnings WHERE user_id=? AND chat_id=?",
            (user_id, chat_id)
        )
