
import pytest


@pytest.fixture
def points_setup(client):
    # 1. Create a room
    room_response = client.post(
        "/rooms/",
        json={"year": 2026}
    )
    assert room_response.status_code == 200
    room_id = room_response.json()["id"]

    # 2. Create a player
    user_response = client.post(
        "/users/",
        json={"name": "Mehdi"}
    )
    assert user_response.status_code == 200
    player_id = user_response.json()["id"]

    # 3. Add player to room
    join_response = client.post(
        f"/rooms/{room_id}",
        json={"player_id": player_id}
    )
    assert join_response.status_code == 200

    # 4. Create a country
    country_response = client.post(
        "/country/",
        json={
            "country_name": "Finland",
            "wins": 1,
            "last_participation_year": 2025,
            "last_participation_pos": 1
        }
    )
    assert country_response.status_code == 200
    country_id = country_response.json()["id"]

    return {
        "room_id": room_id,
        "player_id": player_id,
        "country_id": country_id
    }


def test_create_points(client, points_setup):
    data = points_setup

    response = client.post(
        f"/points/{data['room_id']}/{data['player_id']}/{data['country_id']}",
        json={"points": 12}
    )

    assert response.status_code == 200
    assert response.json()["points"] == 12
    assert response.json()["player_id"] == data["player_id"]
    assert response.json()["room_id"] == data["room_id"]


def test_create_points_invalid_player(client, points_setup):
    data = points_setup

    response = client.post(
        f"/points/{data['room_id']}/invalid-player/{data['country_id']}",
        json={"points": 12}
    )

    assert response.status_code == 404


def test_get_all_points_from_user(client, points_setup):
    data = points_setup

    client.post(
        f"/points/{data['room_id']}/{data['player_id']}/{data['country_id']}",
        json={"points": 12}
    )

    response = client.get(
        f"/points/{data['room_id']}/{data['player_id']}"
    )

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["points"] == 12


def test_get_all_points_empty(client, points_setup):
    data = points_setup

    response = client.get(
        f"/points/{data['room_id']}/{data['player_id']}"
    )

    assert response.status_code == 200
    assert response.json() == []


def test_get_points_from_country(client, points_setup):
    data = points_setup

    client.post(
        f"/points/{data['room_id']}/{data['player_id']}/{data['country_id']}",
        json={"points": 12}
    )

    response = client.get(
        f"/points/{data['room_id']}/{data['player_id']}/{data['country_id']}"
    )

    assert response.status_code == 200
    assert response.json()["points"] == 12


def test_update_points(client, points_setup):
    data = points_setup

    client.post(
        f"/points/{data['room_id']}/{data['player_id']}/{data['country_id']}",
        json={"points": 12}
    )

    response = client.patch(
        f"/points/{data['room_id']}/{data['player_id']}/{data['country_id']}",
        json={"points": 10}
    )

    assert response.status_code == 200
    assert response.json()["points"] == 10


def test_update_position(client, points_setup):
    data = points_setup

    create_response = client.post(
        f"/points/{data['room_id']}/{data['player_id']}/{data['country_id']}",
        json={"points": 12}
    )

    point_id = create_response.json()["id"]

    response = client.patch(
        f"/points/position/{point_id}",
        json={"position": 1}
    )

    assert response.status_code == 200
    assert response.json()["position"] == 1


def test_update_nonexistent_points(client, points_setup):
    data = points_setup

    response = client.patch(
        f"/points/{data['room_id']}/{data['player_id']}/{data['country_id']}",
        json={"points": 10}
    )

    assert response.status_code == 404


def test_update_nonexistent_position(client):
    response = client.patch(
        "/points/position/999999",
        json={"position": 1}
    )

    assert response.status_code == 404


def test_create_points_missing_body_field(client, points_setup):
    data = points_setup

    response = client.post(
        f"/points/{data['room_id']}/{data['player_id']}/{data['country_id']}",
        json={}
    )

    assert response.status_code == 422
