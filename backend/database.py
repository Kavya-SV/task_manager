from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
import os
db = "postgresql://postgres.hllohjdfpxvqhqafavex:PVasantha%4007.@aws-1-ap-southeast-2.pooler.supabase.com:6543/postgres"

engine = create_engine(db)

SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()