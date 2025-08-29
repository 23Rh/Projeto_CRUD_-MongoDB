# Configuração dos BDs

# Conectando ao BD SQL (usando SQLite para desenvolvimento)
SQLALCHEMY_DATABASE_URI = "sqlite:///bdpos.db"

# Conectando ao bd NoSQl Mongodb
MONGO_URL = "mongodb://localhost:27017"
MONGO_DB = "vendas"
MONGO_COLLECTION = "dashboard"