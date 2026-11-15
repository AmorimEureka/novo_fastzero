from fastapi import FastAPI
from http import HTTPStatus

from schemas import Message

app = FastAPI(title='Projeto Teste Prontopicardio 💙')


@app.get(
        '/',
        status_code=HTTPStatus.OK,
        response_model=Message
    )
def read_root():
    return {'message': 'Olá, nuno!'}
