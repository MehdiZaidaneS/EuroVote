
from crud import country
from models.country import Country


# ==========================================
# CREATE COUNTRY
# ==========================================

def test_create_country_successfully(db):
    new_country = country.create_country(
        db, "Malta", 0, 2026, 17
    )

    saved_country = db.query(Country).filter(
        Country.country_name == "Malta"
    ).first()

    assert new_country is not None
    assert saved_country is not None
    assert saved_country.id == new_country.id
    assert saved_country.country_name == "Malta"
    assert saved_country.wins == 0
    assert saved_country.last_participation_year == 2026
    assert saved_country.last_participation_pos == 17


def test_create_existing_country(db):
    country.create_country(db, "Malta", 0, 2026, 17)

    repeated_country = country.create_country(
        db, "Malta", 0, 2026, 17
    )

    assert repeated_country is None


def test_create_multiple_countries(db):
    malta = country.create_country(
        db, "Malta", 0, 2026, 17
    )

    albania = country.create_country(
        db, "Albania", 1, 2024, 5
    )

    assert malta is not None
    assert albania is not None
    assert malta.id != albania.id


# ==========================================
# GET ALL COUNTRIES
# ==========================================

def test_get_all_countries(db):
    country.create_country(db, "Malta", 0, 2026, 17)
    country.create_country(db, "Albania", 1, 2024, 5)

    found_countries = country.get_all_countries(db)

    assert found_countries is not None
    assert len(found_countries) == 2


def test_get_all_countries_empty(db):
    found_countries = country.get_all_countries(db)

    assert found_countries == []


def test_get_all_countries_returns_country_objects(db):
    country.create_country(db, "Malta", 0, 2026, 17)

    found_countries = country.get_all_countries(db)

    assert len(found_countries) == 1
    assert isinstance(found_countries[0], Country)
    assert found_countries[0].country_name == "Malta"


# ==========================================
# GET COUNTRY
# ==========================================

def test_get_country_successfully(db):
    new_country = country.create_country(
        db, "Malta", 0, 2026, 17
    )

    result = country.get_country(db, new_country.id)

    assert result is not None
    assert result.id == new_country.id
    assert result.country_name == "Malta"


def test_get_country_not_found(db):
    result = country.get_country(db, 999)

    assert result is None


def test_get_country_returns_correct_country(db):
    country.create_country(db, "Malta", 0, 2026, 17)

    albania = country.create_country(
        db, "Albania", 1, 2024, 5
    )

    result = country.get_country(db, albania.id)

    assert result is not None
    assert result.id == albania.id
    assert result.country_name == "Albania"
