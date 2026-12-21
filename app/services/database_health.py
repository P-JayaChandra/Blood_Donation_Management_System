"""Database readiness checks and safe diagnostic summaries."""
from sqlalchemy import text

def check_database_connection(engine):
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
        return {"ok": True, "message": "Database connection successful."}
    except Exception:
        # Avoid returning credentials or raw driver errors to the browser.
        return {"ok": False, "message": "Database connection failed; check server logs."}

def table_row_count(session, model):
    return session.query(model).count()

def database_summary(session, models):
    return {model.__tablename__: table_row_count(session, model) for model in models}

def validate_database_url(url):
    return bool(url and url.startswith(("mysql+pymysql://", "sqlite:///")))
