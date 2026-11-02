
from uuid import uuid4


# Helper functions

def create_test_room(client):
    response = client.post(
        "/rooms/",
        json={"year": 2026}
    )

    assert response.status_code == 200
    return response.json()


def create_test_user(client):
    response = client.post(
        "/users/",
        json={"name": "TestUser"}
    )

    assert response.status_code == 200
    return response.json()


# CREATE ROOM

def test_create_room_endpoint(client):

    response = client.post(
        "/rooms/",
        json={"year": 2026}
    )

    assert response.status_code == 200

    data = response.json()

    assert data["id"] is not None
    assert data["year"] == 2026
    assert len(data["code"]) == 10
    assert data["code"].isalpha()
    assert data["code"].isupper()
    assert data["players"] == []


# GET ALL ROOMS

def test_get_all_rooms_endpoint(client):

    create_test_room(client)
    create_test_room(client)

    response = client.get("/rooms/")

    assert response.status_code == 200

    data = response.json()

    assert len(data) == 2


def test_get_all_rooms_empty(client):

    response = client.get("/rooms/")

    assert response.status_code == 200
    assert response.json() == []


# GET ROOM BY ID

def test_get_room_by_id_endpoint(client):

    created_room = create_test_room(client)

    room_id = created_room["id"]

    response = client.get(f"/rooms/{room_id}")

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == room_id
    assert data["year"] == 2026
    assert data["code"] == created_room["code"]


def test_get_room_by_invalid_id(client):

    invalid_id = str(uuid4())

    response = client.get(f"/rooms/{invalid_id}")

    assert response.status_code == 404
    assert response.json()["detail"] == "Room not found"


# GET ROOM BY CODE

def test_get_room_by_code_endpoint(client):

    created_room = create_test_room(client)

    room_code = created_room["code"]

    response = client.get(f"/rooms/code/{room_code}")

    assert response.status_code == 200

    data = response.json()

    assert data["code"] == room_code
    assert data["id"] == created_room["id"]


def test_get_room_by_invalid_code(client):

    response = client.get("/rooms/code/INVALID123")

    assert response.status_code == 404
    assert response.json()["detail"] == "Room not found"


# JOIN ROOM

def test_join_room_endpoint(client):

    created_room = create_test_room(client)
    created_user = create_test_user(client)

    room_id = created_room["id"]
    player_id = created_user["id"]

    response = client.post(
        f"/rooms/{room_id}",
        json={"player_id": player_id}
    )

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == room_id
    assert len(data["players"]) == 1
    assert data["players"][0]["id"] == player_id
    assert data["players"][0]["name"] == "TestUser"


def test_join_room_with_invalid_room(client):

    created_user = create_test_user(client)

    invalid_room_id = str(uuid4())

    response = client.post(
        f"/rooms/{invalid_room_id}",
        json={"player_id": created_user["id"]}
    )

    assert response.status_code == 404

    assert response.json()["detail"] == (
        "Room or player not found, or player already joined"
    )


def test_join_room_with_invalid_player(client):

    created_room = create_test_room(client)

    invalid_player_id = str(uuid4())

    response = client.post(
        f"/rooms/{created_room['id']}",
        json={"player_id": invalid_player_id}
    )

    assert response.status_code == 404

    assert response.json()["detail"] == (
        "Room or player not found, or player already joined"
    )


def test_join_room_twice(client):

    created_room = create_test_room(client)
    created_user = create_test_user(client)

    room_id = created_room["id"]
    player_id = created_user["id"]

    # First join should succeed
    first_response = client.post(
        f"/rooms/{room_id}",
        json={"player_id": player_id}
    )

    assert first_response.status_code == 200

    # Second join should fail
    second_response = client.post(
        f"/rooms/{room_id}",
        json={"player_id": player_id}
    )

    assert second_response.status_code == 404

    assert second_response.json()["detail"] == (
        "Room or player not found, or player already joined"
    )


# VALIDATION

def test_create_room_without_year(client):

    response = client.post(
        "/rooms/",
        json={}
    )

    assert response.status_code == 422
