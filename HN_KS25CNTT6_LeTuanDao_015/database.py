from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

URL = 'mysql+pymysql://daolt:12345678@127.0.0.1:3306/it_asset_db'

engine = create_engine(URL)

LocalSession = sessionmaker(
    bind=engine,
    autoflush=False,
    expire_on_commit=False
)

def get_db():
    db = LocalSession()
    try:
        yield db
    finally:
        db.close()