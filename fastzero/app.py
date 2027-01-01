from http import HTTPStatus

from fastapi import FastAPI, HTTPException
from sqlalchemy import create_engine, select
from sqlalchemy.orm import Session

from fastzero.models import User
from fastzero.settings import Settings

from .schemas import Message, UserDB, UserList, UserPublic, UserSchema

app = FastAPI(title='Projeto Teste Prontopicardio 💙')

database = []


@app.get('/', status_code=HTTPStatus.OK, response_model=Message)
def read_root():
    return {'message': 'Olá, nuno!'}


# @app.post(
#         '/users/',
#         status_code=HTTPStatus.CREATED,
#         response_model=UserPublic
# )
# def create_user(
#     user: UserSchema
# ):
#     # breakpoint() # ´L´ ou ´q´
#     return user


@app.post('/users/', status_code=HTTPStatus.CREATED, response_model=UserPublic)
def create_user_db(user: UserSchema):
    user_with_id = UserDB(
        **user.model_dump(),
        id=len(database) + 1,
        # username=user.username,
        # email=user.email,
        # password=user.password,
        # id=len(database) + 1
    )

    database.append(user_with_id)

    # breakpoint()

    return user_with_id


@app.post('/users_db_validation/', status_code=HTTPStatus.CREATED, response_model=UserPublic)
def create_user_db_validation(user: UserSchema):
    engine = create_engine(Settings().DATABASE_URL)

    session = Session(engine)

    db_user = session.scalar(
        select(User).where(
            (User.email == user.email) | (User.username == user.username)
        )
    )

    if db_user:
        if db_user.username == user.username:
            raise HTTPException(
                detail='Username alread exists!',
                status_code=HTTPStatus.CONFLICT,
            )
        elif db_user.email == user.email:
            raise HTTPException(
                DETAIL='eMAIL already exists!', status_code=HTTPStatus.CONFLICT
            )

    db_user = User(**user.model_dump())

    session.add(db_user)
    session.commit()
    session.refresh(db_user)

    return db_user


# -----------------------------------------------------------------------
@app.get('/users/', status_code=HTTPStatus.OK, response_model=UserList)
def read_users():
    return {'users': database}


# -----------------------------------------------------------------------
@app.get(
    '/users/{user_id}', status_code=HTTPStatus.OK, response_model=UserPublic
)
def get_users(user_id: int):

    if user_id < 1 or user_id > len(database):
        raise HTTPException(
            status_code=HTTPStatus.NOT_FOUND, detail='Deu ruim!! Não acahado'
        )

    # breakpoint()

    return database[user_id - 1]


# -----------------------------------------------------------------------
@app.put(
    '/users/{user_id}', status_code=HTTPStatus.OK, response_model=UserPublic
)
def update_user(user_id: int, user: UserSchema):
    user_with_id = UserDB(**user.model_dump(), id=user_id)

    if user_id < 1 or user_id > len(database):
        raise HTTPException(
            status_code=HTTPStatus.NOT_FOUND, detail='Deu ruim!! Não acahado'
        )

    database[user_id - 1] = user_with_id

    # breakpoint()

    return user_with_id


# -----------------------------------------------------------------------
@app.delete(
    '/users/{user_id}', status_code=HTTPStatus.OK, response_model=Message
)
def delete_user(user_id: int):

    if user_id < 1 or user_id > len(database):
        raise HTTPException(
            status_code=HTTPStatus.NOT_FOUND,
            detail='Deu ruim!! Não acahado para deleção',
        )

    del database[user_id - 1]

    # breakpoint()

    return {'message': 'User Deleted'}
