from sqlalchemy import create_engine

DATABASE_URL = 'mysql+pymysql://appuser:app_password@localhost:5432/testdb'

engine = create_engine(DATABASE_URL, echo=True)

