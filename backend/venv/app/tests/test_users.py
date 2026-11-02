from crud import user


def test_create_user(db):
    new_user = user.create_user(db, "Mehdi")

    assert new_user is not None
    assert new_user.name == "Mehdi"
    assert new_user.id is not None



def test_create_user_returns_existing_user(db):
    first_user = user.create_user(db, "Mehdi")
    second_user = user.create_user(db, "Mehdi")

    assert second_user is None



def test_get_user(db):
    new_user = user.create_user(db, "Mehdi")

    found_user = user.get_user(db, new_user.id)

    assert found_user is not None
    assert found_user.id == new_user.id
    assert found_user.name == "Mehdi"


def test_get_users(db):
    new_user = user.create_user(db, "Mehdi")
    new_user_2 = user.create_user(db, "Pedro")

    found_users = user.get_users(db)

    assert found_users is not None
    assert len(found_users) == 2