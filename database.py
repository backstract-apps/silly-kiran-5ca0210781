

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-8251e753762c4669a886003462b0e7ad-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NjczNzM2MTYsInAiOnsicm9hIjp7Im5zIjpbIjEyYjY5YTIwLTJhNzctNGQzOC05YTFiLThiMjM0ZGY4YWZkNSJdfSwicnciOnsibnMiOlsiMTJiNjlhMjAtMmE3Ny00ZDM4LTlhMWItOGIyMzRkZjhhZmQ1Il19fSwicmlkIjoiZjdmNDc0ZjctNjJhMC00N2E5LTk4NGQtZmMzZGNhYTExN2VkIn0.TvkOLO2I3-OU3PDmFle-8NI5CjM9CM_-3VU75T7VVU43N7HBzxgS87X5I_5Gh4Ph68nahRY8PSBIU7zve8mfDQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

