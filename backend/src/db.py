from sqlmodel import create_engine, Session

DATABASE_URL = "your_neon_database_connection_string"  # Replace with your Neon database URL

engine = create_engine(DATABASE_URL, echo=True)


def get_session():
    with Session(engine) as session:
        yield session
