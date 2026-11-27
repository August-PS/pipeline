from pathlib import Path
from dotenv import load_dotenv
import os

# Diretório principal
ROOT_DIR = Path(__file__).resolve().parents[2]

# Carregar variáveis de ambiente
load_dotenv(ROOT_DIR / ".env")

# Diretórios dos dados
DATA_ORIGEM = ROOT_DIR / "data" / "origem"
DATA_BRONZE = ROOT_DIR / "data" / "bronze"
DATA_SILVER = ROOT_DIR / "data" / "silver"

# Configurações do PostgreSQL
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")