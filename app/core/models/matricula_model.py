
from sqlalchemy import (
    Column,
    Integer,
    String,
    ForeignKey,
    UniqueConstraint,
)

from app.core.configs import settings


class MatriculaModel(settings.DBBaseModel):
    __tablename__ = "matricula"

    __table_args__ = (
        UniqueConstraint(
            "id_institucional",
            "id_curso",
            name="uq_matricula_aluno_curso",
        ),
    )

    id_matricula = Column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    id_institucional = Column(
        Integer,
        ForeignKey("aluno.id_institucional"),
        nullable=False
    )

    id_curso = Column(
        Integer,
        ForeignKey("cursos.id_curso"),
        nullable=False
    )

    faltas = Column(
        Integer,
        nullable=False
    )

    grade_de_horarios = Column(
        String(100),
        nullable=False
    )

    notas = Column(
        String(100),
        nullable=False
    )
