from sqlalchemy import Column, Integer, String
from app.core.configs import settings

class AlunoModel(settings.DBBaseModel):
    __tablename__ = "aluno"
    id_institucional = Column(
        Integer,
        primary_key=True,
        autoincrement=True
    )
    email = Column(
        String(255),
        unique=True,
        nullable=False
    )
    nome = Column(String(150))
    senha = Column(String(255))
