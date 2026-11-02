
# CREATE COUNTRY

def test_create_country_endpoint(client):

    response = client.post(
        "/country/",
        json={
            "country_name": "Finland",
            "wins": 1,
            "last_participation_year": 2026,
            "last_participation_pos": 1
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["id"] is not None
    assert data["country_name"] == "Finland"
    assert data["wins"] == 1
    assert data["last_participation_year"] == 2026
    assert data["last_participation_pos"] == 1


# GET ALL COUNTRIES

def test_get_all_countries_endpoint(client):

    client.post(
        "/country/",
        json={
            "country_name": "Finland",
            "wins": 1,
            "last_participation_year": 2026,
            "last_participation_pos": 1
        }
    )

    client.post(
        "/country/",
        json={
            "country_name": "Sweden",
            "wins": 7,
            "last_participation_year": 2026,
            "last_participation_pos": 2
        }
    )

    response = client.get("/country/")

    assert response.status_code == 200

    data = response.json()

    assert len(data) == 2

    country_names = [
        country["country_name"] for country in data
    ]

    assert "Finland" in country_names
    assert "Sweden" in country_names


def test_get_all_countries_empty(client):

    response = client.get("/country/")

    assert response.status_code == 200
    assert response.json() == []


# GET COUNTRY BY ID

def test_get_country_by_id_endpoint(client):

    created_country = client.post(
        "/country/",
        json={
            "country_name": "Finland",
            "wins": 1,
            "last_participation_year": 2026,
            "last_participation_pos": 1
        }
    ).json()

    country_id = created_country["id"]

    response = client.get(f"/country/{country_id}")

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == country_id
    assert data["country_name"] == "Finland"
    assert data["wins"] == 1


def test_get_country_with_invalid_id(client):

    invalid_id = 999999

    response = client.get(f"/country/{invalid_id}")

    assert response.status_code == 404


# VALIDATION

def test_create_country_without_name(client):

    response = client.post(
        "/country/",
        json={
            "wins": 1,
            "last_participation_year": 2026,
            "last_participation_pos": 1
        }
    )

    assert response.status_code == 422


def test_create_country_with_invalid_data(client):

    response = client.post(
        "/country/",
        json={
            "country_name": "Finland",
            "wins": "not-a-number",
            "last_participation_year": 2026,
            "last_participation_pos": 1
        }
    )

    assert response.status_code == 422
