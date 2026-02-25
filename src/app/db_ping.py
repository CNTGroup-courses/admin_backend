from .infrastructure.db.mysql import mysql_conn


def ping_mysql() -> str:
    with mysql_conn() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT 1")
            cur.fetchone()
    return "ok"
