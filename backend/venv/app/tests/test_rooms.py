
from crud import room
from crud import user
from models.room import Room


# ==========================================
# CREATE ROOM
# ==========================================

def test_create_room_successfully(db):
    new_room = room.create_room(db, 2026)

    saved_room = db.query(Room).filter(
        Room.id == new_room.id
    ).first()

    assert new_room is not None
    assert saved_room is not None
    assert len(new_room.code) == 10
    assert new_room.code.isalpha()
    assert new_room.code.isupper()
    assert new_room.year == 2026


def test_create_multiple_rooms(db):
    first_room = room.create_room(db, 2025)
    second_room = room.create_room(db, 2026)

    assert first_room.id != second_room.id
    assert first_room.code != second_room.code


def test_create_room_with_different_years(db):
    first_room = room.create_room(db, 2025)
    second_room = room.create_room(db, 2026)

    assert first_room.year == 2025
    assert second_room.year == 2026


# ==========================================
# JOIN ROOM
# ==========================================

def test_join_room_successfully(db):
    new_room = room.create_room(db, 2026)
    new_user = user.create_user(db, "Mehdi")

    joined_room = room.join_room(db, new_room.id, new_user.id)

    assert joined_room is not None
    assert new_user in joined_room.players


def test_join_room_saved_in_database(db):
    new_room = room.create_room(db, 2026)
    new_user = user.create_user(db, "Mehdi")

    room.join_room(db, new_room.id, new_user.id)

    saved_room = room.get_room(db, new_room.id)

    assert new_user in saved_room.players


def test_user_cannot_join_room_twice(db):
    new_room = room.create_room(db, 2026)
    new_user = user.create_user(db, "Mehdi")

    room.join_room(db, new_room.id, new_user.id)

    result = room.join_room(db, new_room.id, new_user.id)

    assert result is None
    assert len(new_room.players) == 1


def test_join_nonexistent_room(db):
    new_user = user.create_user(db, "Mehdi")

    result = room.join_room(db, "invalid-room-id", new_user.id)

    assert result is None


def test_join_room_with_nonexistent_user(db):
    new_room = room.create_room(db, 2026)

    result = room.join_room(db, new_room.id, "invalid-user-id")

    assert result is None


def test_multiple_users_can_join_same_room(db):
    new_room = room.create_room(db, 2026)

    first_user = user.create_user(db, "Mehdi")
    second_user = user.create_user(db, "Sanni")

    room.join_room(db, new_room.id, first_user.id)
    room.join_room(db, new_room.id, second_user.id)

    assert len(new_room.players) == 2
    assert first_user in new_room.players
    assert second_user in new_room.players


# ==========================================
# GET ALL ROOMS
# ==========================================

def test_get_all_rooms(db):
    room.create_room(db, 2026)
    room.create_room(db, 2025)

    found_rooms = room.get_all_rooms(db)

    assert found_rooms is not None
    assert len(found_rooms) == 2


def test_get_all_rooms_empty(db):
    found_rooms = room.get_all_rooms(db)

    assert found_rooms == []


# ==========================================
# GET ROOM
# ==========================================

def test_get_room_successfully(db):
    new_room = room.create_room(db, 2025)

    found_room = room.get_room(db, new_room.id)

    assert found_room is not None
    assert found_room.id == new_room.id
    assert found_room.year == 2025


def test_get_nonexistent_room(db):
    found_room = room.get_room(db, "invalid-room-id")

    assert found_room is None


# ==========================================
# GET ROOM BY CODE
# ==========================================

def test_get_room_code_successfully(db):
    new_room = room.create_room(db, 2025)

    found_room = room.get_room_code(db, new_room.code)

    assert found_room is not None
    assert found_room.id == new_room.id
    assert found_room.code == new_room.code


def test_get_room_with_invalid_code(db):
    found_room = room.get_room_code(db, "INVALID123")

    assert found_room is None


def test_get_room_code_does_not_return_other_room(db):
    first_room = room.create_room(db, 2025)
    second_room = room.create_room(db, 2026)

    found_room = room.get_room_code(db, first_room.code)

    assert found_room is not None
    assert found_room.id == first_room.id
    assert found_room.id != second_room.id
