
from uuid import uuid4


# CREATE USER

def test_create_user_endpoint(client):

    response = client.post(
        "/users/",
        json={"name": "Mehdi"}
    )

    assert response.status_code == 200

    data = response.json()

    assert data["id"] is not None
    assert data["name"] == "Mehdi"


def test_create_user_with_duplicate_name(client):

    first_response = client.post(
        "/users/",
        json={"name": "Mehdi"}
    )

    assert first_response.status_code == 200

    second_response = client.post(
        "/users/",
        json={"name": "Mehdi"}
    )

    assert second_response.status_code == 409

    assert second_response.json()["detail"] == "Username already exists"


# GET ALL USERS

def test_get_all_users_endpoint(client):

    client.post("/users/", json={"name": "Mehdi"})
    client.post("/users/", json={"name": "Sanni"})

    response = client.get("/users/")

    assert response.status_code == 200

    data = response.json()

    assert len(data) == 2

    names = [user["name"] for user in data]

    assert "Mehdi" in names
    assert "Sanni" in names


def test_get_all_users_empty(client):

    response = client.get("/users/")

    assert response.status_code == 200
    assert response.json() == []


# GET USER BY ID

def test_get_user_by_id_endpoint(client):

    created_user = client.post(
        "/users/",
        json={"name": "Mehdi"}
    ).json()

    user_id = created_user["id"]

    response = client.get(f"/users/{user_id}")

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == user_id
    assert data["name"] == "Mehdi"


def test_get_user_with_invalid_id(client):

    invalid_id = str(uuid4())

    response = client.get(f"/users/{invalid_id}")

    assert response.status_code == 404


# VALIDATION

def test_create_user_without_name(client):

    response = client.post(
        "/users/",
        json={}
    )

    assert response.status_code == 422
