from pathlib import Path
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base


# obtengo la ruta del directorio actual para definir la ruta de la base de datos en sqlite
BASE_DIR = Path(__file__).resolve().parent
DATABASE_PATH = BASE_DIR / 'database.db'    

# creo la ruta de la base de datos en sqlite
DATABASE_URL = f'sqlite:///{DATABASE_PATH}'

# valido que la ruta de la base de datos exista, si no existe la creo
if not DATABASE_PATH.exists():
    DATABASE_PATH.touch()

engine = create_engine(DATABASE_URL, echo=True)
Base = declarative_base()
Session = sessionmaker(bind=engine)
session = Session()