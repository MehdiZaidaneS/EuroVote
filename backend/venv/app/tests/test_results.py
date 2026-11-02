
from crud import result
from crud import country
from models.result import Result


# ==========================================
# CREATE RESULT
# ==========================================

def test_create_result_successfully(db):
    new_country = country.create_country(
        db, "Malta", 0, 2026, 17
    )

    new_result = result.create_result(
        db, new_country.id, 2, 23, 2026,
        "BesaKokedima", "Titan", "La mejor", "img.url"
    )

    assert new_result is not None
    assert new_result.country_id == new_country.id
    assert new_result.points == 2
    assert new_result.position == 23
    assert new_result.year == 2026
    assert new_result.artist == "BesaKokedima"
    assert new_result.song == "Titan"
    assert new_result.info == "La mejor"
    assert new_result.img == "img.url"


def test_create_result_saved_in_database(db):
    new_country = country.create_country(
        db, "Malta", 0, 2026, 17
    )

    new_result = result.create_result(
        db, new_country.id, 2, 23, 2026,
        "BesaKokedima", "Titan", "La mejor", "img.url"
    )

    saved_result = db.query(Result).filter(
        Result.id == new_result.id
    ).first()

    assert saved_result is not None
    assert saved_result.id == new_result.id


def test_create_multiple_results(db):
    malta = country.create_country(
        db, "Malta", 0, 2026, 17
    )

    albania = country.create_country(
        db, "Albania", 1, 2024, 5
    )

    result_1 = result.create_result(
        db, malta.id, 2, 23, 2026,
        "BesaKokedima", "Titan", "Info Malta", "img.url"
    )

    result_2 = result.create_result(
        db, albania.id, 10, 1, 2026,
        "Artist", "Song", "Info Albania", "img.url"
    )

    assert result_1 is not None
    assert result_2 is not None
    assert result_1.id != result_2.id


# ==========================================
# GET RESULTS BY YEAR
# ==========================================

def test_get_results_by_year(db):
    new_country = country.create_country(
        db, "Malta", 0, 2026, 17
    )

    result.create_result(
        db, new_country.id, 2, 23, 2026,
        "BesaKokedima", "Titan", "La mejor", "img.url"
    )

    results = result.get_results_by_year(db, 2026)

    assert results is not None
    assert len(results) == 1
    assert results[0].year == 2026


def test_get_multiple_results_by_year(db):
    malta = country.create_country(
        db, "Malta", 0, 2026, 17
    )

    albania = country.create_country(
        db, "Albania", 1, 2024, 5
    )

    result.create_result(
        db, malta.id, 2, 23, 2026,
        "Artist 1", "Song 1", "Info 1", "img1.url"
    )

    result.create_result(
        db, albania.id, 10, 1, 2026,
        "Artist 2", "Song 2", "Info 2", "img2.url"
    )

    results = result.get_results_by_year(db, 2026)

    assert len(results) == 2


def test_get_results_by_year_empty(db):
    results = result.get_results_by_year(db, 2026)

    assert results == []


def test_get_results_by_year_does_not_return_other_years(db):
    new_country = country.create_country(
        db, "Malta", 0, 2026, 17
    )

    result.create_result(
        db, new_country.id, 2, 23, 2025,
        "Artist", "Song", "Info", "img.url"
    )

    results = result.get_results_by_year(db, 2026)

    assert results == []


# ==========================================
# GET RESULTS BY COUNTRY
# ==========================================

def test_get_results_by_country(db):
    new_country = country.create_country(
        db, "Malta", 0, 2026, 17
    )

    result.create_result(
        db, new_country.id, 2, 23, 2026,
        "BesaKokedima", "Titan", "La mejor", "img.url"
    )

    results = result.get_results_by_country(db, new_country.id)

    assert results is not None
    assert len(results) == 1
    assert results[0].country_id == new_country.id


def test_get_results_by_country_empty(db):
    new_country = country.create_country(
        db, "Malta", 0, 2026, 17
    )

    results = result.get_results_by_country(db, new_country.id)

    assert results == []


def test_get_results_by_country_not_found(db):
    results = result.get_results_by_country(db, 999)

    assert results == []
