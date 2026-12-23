from http import HTTPStatus

from fastapi import FastAPI, HTTPException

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
