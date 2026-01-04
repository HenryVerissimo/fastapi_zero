from http import HTTPStatus

from fastapi.testclient import TestClient

from fastapi_zero.app import app


def test_root_deve_retornar_ok_e_ola_mundo() -> None:
    """
    Esse teste tem 3 etapas (AAA)
    - A: Arrange - Arranjo
    - A: act - Executa a coisa (o SUT)
    - A: assert - Garanta que A é A
    """

    client = TestClient(app)

    response = client.get("/")

    assert response.status_code == HTTPStatus.OK
    assert response.json() == {"message": "Olá mundo!"}
