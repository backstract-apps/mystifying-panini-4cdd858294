

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-47b2ed95030f4a24944658ade32a586f-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NjY2NjU3MjQsInAiOnsicm9hIjp7Im5zIjpbIjEwYjQ1ZTAzLWU0ZWMtNDU0Yy1hNTQyLThjZjUxYzZjODhlZSJdfSwicnciOnsibnMiOlsiMTBiNDVlMDMtZTRlYy00NTRjLWE1NDItOGNmNTFjNmM4OGVlIl19fSwicmlkIjoiZWYyZDFjZjEtYjFlNS00MTU3LTg3MDctOWFmNzYzM2QzODFmIn0.gg_fZg33EurbYLEwWUGj4F3zCpeooszfhilO6ojcGDQBLdKKKCLBrvIw4L3OcEWDqdDMgX0C7SN-W0gSXAUbDA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

