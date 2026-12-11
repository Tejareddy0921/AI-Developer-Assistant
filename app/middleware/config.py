import os 
from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine
from dotenv import load_dotenv

load_dotenv()



DB_URL =os.getenv("DB_URL")
SECRET_KEY =os.getenv("SECRET_KEY")
ALGORITHM = os.getenv("ALGORITHM", "HS256")
if not DB_URL:
    raise RuntimeError("DB_URL must set in .env file")
if not SECRET_KEY:
    raise RuntimeError("SECRET_KEY must set in .env file")
if not ALGORITHM:
    raise RuntimeError("ALGORITHM must set in .env file")



engine =create_engine(DB_URL)
Sessionlocal = sessionmaker(autoflush=False,autocommit=False,bind=engine)


def get_db():
    db = Sessionlocal()
    try:
        yield db
    finally:
        db.close()
