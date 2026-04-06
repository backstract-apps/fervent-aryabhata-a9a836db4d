

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-10a8df70e00d4d35b74f86b296b79dfe-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzU0NTMwNjEsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQ2MTNmLTlkMDEtN2FjOS1hNjE1LWJhMWY1YzNjMmVkYSJdfSwicnciOnsibnMiOlsiMDE5ZDYxM2YtOWQwMS03YWM5LWE2MTUtYmExZjVjM2MyZWRhIl19fSwicmlkIjoiOWE2NmI4ZjQtMmE0NC00YzY1LWIzMWItMzRiZjNkY2QxZDk2In0.zw0S3bb3HDqB9cDhZk5zJb-SZDsqg4XpP72y8vyNbW1xWu3vP4pOlcrEW_fXie-GuEXc8sIZN0L1sxA5A0YDDw",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

