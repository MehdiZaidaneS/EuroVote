
from crud import points
from crud import room
from crud import country
from crud import user
from models.points import Points


# ==========================================
# GIVE POINTS
# ==========================================

def test_give_points_successfully(db):
    new_room = room.create_room(db, 2026)
    new_user = user.create_user(db, "Mehdi")
    room.join_room(db, new_room.id, new_user.id)
    new_country = country.create_country(db, "Malta", 0, 2026, 17)

    new_points = points.give_points(
        db, new_country.id, 10, new_user.id, new_room.id
    )

    assert new_points is not None
    assert new_points.points == 10
    assert new_points.country_id == new_country.id
    assert new_points.player_id == new_user.id
    assert new_points.room_id == new_room.id

    saved_points = db.query(Points).filter(
        Points.id == new_points.id
    ).first()

    assert saved_points is not None


def test_give_points_user_not_found(db):
    new_room = room.create_room(db, 2026)
    new_country = country.create_country(db, "Malta", 0, 2026, 17)

    result = points.give_points(
        db, new_country.id, 10, "nonexistent-user", new_room.id
    )

    assert result is None


def test_give_points_room_not_found(db):
    new_user = user.create_user(db, "Mehdi")
    new_country = country.create_country(db, "Malta", 0, 2026, 17)

    result = points.give_points(
        db, new_country.id, 10, new_user.id, "nonexistent-room"
    )

    assert result is None


def test_give_points_user_not_in_room(db):
    new_room = room.create_room(db, 2026)
    new_user = user.create_user(db, "Mehdi")
    new_country = country.create_country(db, "Malta", 0, 2026, 17)

    result = points.give_points(
        db, new_country.id, 10, new_user.id, new_room.id
    )

    assert result is None


# ==========================================
# UPDATE POINTS
# ==========================================

def test_update_points_successfully(db):
    new_room = room.create_room(db, 2026)
    new_user = user.create_user(db, "Mehdi")
    room.join_room(db, new_room.id, new_user.id)
    new_country = country.create_country(db, "Malta", 0, 2026, 17)

    points.give_points(
        db, new_country.id, 5, new_user.id, new_room.id
    )

    updated_points = points.update_points(
        db, new_country.id, 10, new_user.id, new_room.id
    )

    assert updated_points is not None
    assert updated_points.points == 10
    assert updated_points.country_id == new_country.id
    assert updated_points.player_id == new_user.id
    assert updated_points.room_id == new_room.id


def test_update_points_user_not_found(db):
    new_room = room.create_room(db, 2026)

    result = points.update_points(
        db, 1, 10, "nonexistent-user", new_room.id
    )

    assert result is None


def test_update_points_room_not_found(db):
    new_user = user.create_user(db, "Mehdi")

    result = points.update_points(
        db, 1, 10, new_user.id, "nonexistent-room"
    )

    assert result is None


def test_update_points_user_not_in_room(db):
    new_room = room.create_room(db, 2026)
    new_user = user.create_user(db, "Mehdi")

    result = points.update_points(
        db, 1, 10, new_user.id, new_room.id
    )

    assert result is None


def test_update_points_not_found(db):
    new_room = room.create_room(db, 2026)
    new_user = user.create_user(db, "Mehdi")
    room.join_room(db, new_room.id, new_user.id)

    result = points.update_points(
        db, 999, 10, new_user.id, new_room.id
    )

    assert result is None


# ==========================================
# GIVE POSITION
# ==========================================

def test_give_position_successfully(db):
    new_room = room.create_room(db, 2026)
    new_user = user.create_user(db, "Mehdi")
    room.join_room(db, new_room.id, new_user.id)
    new_country = country.create_country(db, "Malta", 0, 2026, 17)

    new_points = points.give_points(
        db, new_country.id, 10, new_user.id, new_room.id
    )

    updated_points = points.give_position(
        db, new_points.id, 1
    )

    assert updated_points is not None
    assert updated_points.position == 1


def test_give_position_not_found(db):
    result = points.give_position(db, 999, 1)

    assert result is None


# ==========================================
# GET POINT FROM COUNTRY
# ==========================================

def test_get_point_from_country_successfully(db):
    new_room = room.create_room(db, 2026)
    new_user = user.create_user(db, "Mehdi")
    room.join_room(db, new_room.id, new_user.id)
    new_country = country.create_country(db, "Malta", 0, 2026, 17)

    new_points = points.give_points(
        db, new_country.id, 10, new_user.id, new_room.id
    )

    result = points.get_point_from_country(
        db, new_room.id, new_user.id, new_country.id
    )

    assert result is not None
    assert result.id == new_points.id
    assert result.points == 10


def test_get_point_from_country_not_found(db):
    new_room = room.create_room(db, 2026)
    new_user = user.create_user(db, "Mehdi")
    new_country = country.create_country(db, "Malta", 0, 2026, 17)

    result = points.get_point_from_country(
        db, new_room.id, new_user.id, new_country.id
    )

    assert result is None


# ==========================================
# GET ALL POINTS FROM USER
# ==========================================

def test_get_all_points_from_user_successfully(db):
    new_room = room.create_room(db, 2026)
    new_user = user.create_user(db, "Mehdi")
    room.join_room(db, new_room.id, new_user.id)

    malta = country.create_country(db, "Malta", 0, 2026, 17)
    albania = country.create_country(db, "Albania", 1, 2024, 5)

    points.give_points(
        db, malta.id, 10, new_user.id, new_room.id
    )

    points.give_points(
        db, albania.id, 8, new_user.id, new_room.id
    )

    result = points.get_all_points_from_user(
        db, new_room.id, new_user.id
    )

    assert result is not None
    assert len(result) == 2


def test_get_all_points_from_user_empty(db):
    new_room = room.create_room(db, 2026)
    new_user = user.create_user(db, "Mehdi")

    result = points.get_all_points_from_user(
        db, new_room.id, new_user.id
    )

    assert result == []
