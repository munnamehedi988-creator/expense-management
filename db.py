from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base


#DATABASE_URL = "mysql+pymysql://root:root@localhost:3306/munna_schema"
DATABASE_URL ="postgresql+psycopg2://db_munna_user:ZiRYfbtWVronFtYuIJ9QP5bbZk5NdaLF@dpg-dceif40n74is738he1ig-a.virginia-postgres.render.com/db_munna"

engine = create_engine(DATABASE_URL)
session_local = sessionmaker(autocommit=False, autoflush=False, bind=engine)
base = declarative_base()