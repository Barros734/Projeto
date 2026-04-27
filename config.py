class Config:
    SECRET_KEY = "chave-secreta"
    SQLALCHEMY_DATABASE_URI = "mysql+pymysql://root:SuaSenhaAqui@localhost/loja_evangelica"
    SQLALCHEMY_TRACK_MODIFICATIONS = False