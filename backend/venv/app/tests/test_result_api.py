
import pytest


@pytest.fixture
def results_setup(client):
    # Create a country first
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

    return {
        "country_id": country_response.json()["id"]
    }


def test_create_result(client, results_setup):
    country_id = results_setup["country_id"]

    response = client.post(
        "/results/",
        json={
            "country_id": country_id,
            "points": 526,
            "position": 1,
            "year": 2026,
            "artist": "Example Artist",
            "song": "Example Song",
            "info": "Represented Finland",
            "img": "finland.jpg"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["points"] == 526
    assert data["position"] == 1
    assert data["year"] == 2026
    assert data["artist"] == "Example Artist"
    assert data["song"] == "Example Song"


def test_get_results_by_year(client, results_setup):
    country_id = results_setup["country_id"]

    client.post(
        "/results/",
        json={
            "country_id": country_id,
            "points": 526,
            "position": 1,
            "year": 2026,
            "artist": "Example Artist",
            "song": "Example Song",
            "info": "Test result",
            "img": "finland.jpg"
        }
    )

    response = client.get("/results/year/2026")

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["year"] == 2026


def test_get_results_by_year_empty(client):
    response = client.get("/results/year/2099")

    assert response.status_code == 200
    assert response.json() == []


def test_get_results_by_country(client, results_setup):
    country_id = results_setup["country_id"]

    client.post(
        "/results/",
        json={
            "country_id": country_id,
            "points": 526,
            "position": 1,
            "year": 2026,
            "artist": "Example Artist",
            "song": "Example Song",
            "info": "Test result",
            "img": "finland.jpg"
        }
    )

    response = client.get(f"/results/country/{country_id}")

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["year"] == 2026


def test_get_results_by_country_empty(client, results_setup):
    country_id = results_setup["country_id"]

    response = client.get(f"/results/country/{country_id}")

    assert response.status_code == 200
    assert response.json() == []


def test_create_result_missing_fields(client):
    response = client.post(
        "/results/",
        json={
            "country_id": 1,
            "points": 526
        }
    )

    assert response.status_code == 422


def test_create_result_invalid_data(client, results_setup):
    country_id = results_setup["country_id"]

    response = client.post(
        "/results/",
        json={
            "country_id": country_id,
            "points": "invalid",
            "position": 1,
            "year": 2026,
            "artist": "Example Artist",
            "song": "Example Song",
            "info": "Test result",
            "img": "finland.jpg"
        }
    )

    assert response.status_code == 422
