

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-3010b1477b354ce599ecfc3e0280e278-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3ODA2MjQzNDYsInAiOnsicm9hIjp7Im5zIjpbIjAxOWU5NTdiLTQ1MDEtNzhhNi04OWRlLWZjMDhhMGM5OTc4YSJdfSwicnciOnsibnMiOlsiMDE5ZTk1N2ItNDUwMS03OGE2LTg5ZGUtZmMwOGEwYzk5NzhhIl19fSwicmlkIjoiZTYxZWNhYTAtODcyMy00MTFmLWI2YmEtNDY4YTYwZWRlMjY5In0.MlmQgZ0YxhAWsFBWxbFNn0C9BcV59zZEiXVRIML7YAOq4mhr1XMqUNxe5TPxXS5NwkMnIJZjb6RpJgEB1MptBA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

