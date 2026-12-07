
import asyncio
from getpass import getpass

from sqlalchemy import select
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker

from app.core.configs import settings
from app.core.models.professor_model import ProfessorModel
from app.core.security import gerar_hash_senha


async def main():
    email = "professor.teste@certificador.com"

    print("=== Redefinição de senha ===")
    print("E-mail:", email)

    nova_senha = getpass("Digite a nova senha: ")
    confirmacao = getpass("Confirme a nova senha: ")

    if nova_senha != confirmacao:
        print("As senhas não coincidem.")
        return

    if len(nova_senha) < 8:
        print("A senha precisa ter pelo menos 8 caracteres.")
        return

    engine = create_async_engine(settings.DB_URL)
    SessionLocal = async_sessionmaker(
        engine,
        expire_on_commit=False
    )

    try:
        async with SessionLocal() as session:
            resultado = await session.execute(
                select(ProfessorModel).where(
                    ProfessorModel.email == email
                )
            )

            professor = resultado.scalar_one_or_none()

            if professor is None:
                print("Professor não encontrado. Nenhuma alteração realizada.")
                return

            professor.senha = gerar_hash_senha(nova_senha)

            await session.commit()

            print("Senha redefinida com sucesso!")

    except Exception as erro:
        print("Erro:", erro)

    finally:
        await engine.dispose()


if __name__ == "__main__":
    asyncio.run(main())
