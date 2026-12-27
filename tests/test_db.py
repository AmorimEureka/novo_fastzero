from dataclasses import asdict
from datetime import datetime

from sqlalchemy import select

from fastzero.models import User


def test_primeiro_create_user(session):
    novo_usuario = User(
        username='Tobias',
        email='tobias_gato_branco@gmail.com',
        password='guerreiromongol123',
    )

    session.add(novo_usuario)
    session.commit()

    consulta_usuario = session.scalar(
        select(User).where(User.username == 'Tobias')
    )

    # assert novo_usuario.status_code == HTTPStatus.OK
    assert consulta_usuario.username == 'Tobias'


def test_create_user(session, mock_db_time):

    with mock_db_time(model=User, time=datetime(2026, 12, 11)) as time:
        novo_user = User(
            username='alice', email='alice@test', password='secret123'
        )

        session.add(novo_user)
        session.commit()

    with mock_db_time(model=User, time=datetime(2026, 12, 27)) as time_update:
        novo_user.password = 'senha_atualizada'

        session.commit()

        # breakpoint()

    user = session.scalar(select(User).where(User.username == 'alice'))

    # breakpoint()

    # assert user.username == 'alice'
    assert asdict(user) == {
        'id': 1,
        'username': 'alice',
        'email': 'alice@test',
        'password': 'senha_atualizada',
        'created_at': time,
        'updated_at': time_update,
    }
