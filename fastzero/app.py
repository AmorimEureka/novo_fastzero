from fastapi import FastAPI

app = FastAPI(title='Projeto Teste Prontopicardio 💙')


@app.get('/')
def read_root():
    return {'message': 'Olá, nuno!'}
