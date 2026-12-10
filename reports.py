from database import connect

def create_report(reporter_id, chat_id, reason):
    with connect() as db:
        cursor = db.execute(
            """
            INSERT INTO reports (reporter_id, chat_id, reason)
            VALUES (?, ?, ?)
            """,
            (reporter_id, chat_id, reason)
        )
        return cursor.lastrowid

def get_pending_reports():
    with connect() as db:
        return db.execute(
            """
            SELECT id, reporter_id, chat_id, reason, created_at
            FROM reports
            WHERE status = 'pending'
            ORDER BY created_at DESC
            """
        ).fetchall()

def resolve_report(report_id):
    with connect() as db:
        db.execute(
            "UPDATE reports SET status = 'resolved' WHERE id = ?",
            (report_id,)
        )
