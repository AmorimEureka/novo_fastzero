from http import HTTPStatus

# *********** BLOCO DE CODIGO - FIXTURES ***********
# import pytest
# from fastapi.testclient import TestClient

# from fastzero.app import app


# @pytest.fixture
# def client():
#     return TestClient(app)

# **************************************************


def test_ola_mundo(client):
    # client = TestClient(app)

    response = client.get('/')

    assert response.status_code == HTTPStatus.OK
    assert response.json() == {'message': 'Olá, nuno!'}


def test_create_user_db(client):
    # client = TestClient(app)

    response = client.post(
        '/users/',
        json={
            'username': 'alice',
            'email': 'alice@example.com',
            'password': 'secret',
        },
    )

    assert response.status_code == HTTPStatus.CREATED
    assert response.json() == {
        'id': 1,
        'username': 'alice',
        'email': 'alice@example.com',
    }


# -----------------------------------------------------------------------
def test_read_users(client):
    response = client.get('/users/')

    assert response.status_code == HTTPStatus.OK
    assert response.json() == {
        'users': [
            {'id': 1, 'username': 'alice', 'email': 'alice@example.com'},
        ]
    }


# -----------------------------------------------------------------------
def test_read_user_usuario_unico(client):
    response = client.get('/users/1')

    # breakpoint()

    assert response.status_code == HTTPStatus.OK
    assert response.json() == {
        'id': 1,
        'username': 'alice',
        'email': 'alice@example.com'
        }


def test_read_users_raise_error_id_usuario_maior_que_existente(client):
    response = client.get('/users/700')

    assert response.status_code == HTTPStatus.NOT_FOUND
    assert response.json() == {'detail': 'Deu ruim!! Não acahado'}


def test_read_users_raise_error_id_usuario_igual_zero(client):
    response = client.get('/users/0')

    assert response.status_code == HTTPStatus.NOT_FOUND
    assert response.json() == {'detail': 'Deu ruim!! Não acahado'}


def test_read_users_raise_error_id_usuario_menor_que_zero(client):
    response = client.get('/users/-1')

    assert response.status_code == HTTPStatus.NOT_FOUND
    assert response.json() == {'detail': 'Deu ruim!! Não acahado'}


# ------------------------------------------------------------------------
def test_update_users(client):
    response = client.put(
        '/users/1',
        json={
            'username': 'bobuxo',
            'email': 'bobuxo@example.com',
            'password': 'secret',
        },
    )

    assert response.status_code == HTTPStatus.OK
    assert response.json() == {
        'id': 1,
        'username': 'bobuxo',
        'email': 'bobuxo@example.com',
    }


def test_update_users_raise_error_id_usuario_maior_que_existente(client):
    response = client.put(
        '/users/700',
        json={
            'username': 'bobuxo',
            'email': 'bobuxo@example.com',
            'password': 'secret',
        },
    )

    assert response.status_code == HTTPStatus.NOT_FOUND
    assert response.json() == {'detail': 'Deu ruim!! Não acahado'}


def test_update_users_raise_error_id_usuario_igual_zero(client):
    response = client.put(
        '/users/0',
        json={
            'username': 'bobuxo',
            'email': 'bobuxo@example.com',
            'password': 'secret',
        },
    )

    assert response.status_code == HTTPStatus.NOT_FOUND
    assert response.json() == {'detail': 'Deu ruim!! Não acahado'}


def test_update_users_raise_error_id_usuario_menor_que_zero(client):
    response = client.put(
        '/users/-1',
        json={
            'username': 'bobuxo',
            'email': 'bobuxo@example.com',
            'password': 'secret',
        },
    )

    assert response.status_code == HTTPStatus.NOT_FOUND
    assert response.json() == {'detail': 'Deu ruim!! Não acahado'}


# -----------------------------------------------------------------
def test_delete_users(client):
    response = client.delete(
        '/users/1',
    )

    assert response.status_code == HTTPStatus.OK
    assert response.json() == {'message': 'User Deleted'}


def test_delete_users_raise_error_id_usuario_maior_que_existente(client):
    response = client.delete(
        '/users/700',
    )

    assert response.status_code == HTTPStatus.NOT_FOUND
    assert response.json() == {'detail': 'Deu ruim!! Não acahado para deleção'}


def test_delete_users_raise_error_id_usuario_igual_zero(client):
    response = client.delete(
        '/users/0',
    )

    assert response.status_code == HTTPStatus.NOT_FOUND
    assert response.json() == {'detail': 'Deu ruim!! Não acahado para deleção'}


def test_delete_users_raise_error_id_usuario_menor_que_zero(client):
    response = client.delete(
        '/users/-1',
    )

    assert response.status_code == HTTPStatus.NOT_FOUND
    assert response.json() == {'detail': 'Deu ruim!! Não acahado para deleção'}
