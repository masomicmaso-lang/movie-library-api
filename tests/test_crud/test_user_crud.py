from app.crud.user import UserCRUD

def test_create_and_get_user(db_session):
    user = UserCRUD.create_user(
        db=db_session,
        email="test@example.com",
        password="secretpassword",
        first_name="Иван",
        last_name="Петров",
        favorite_genre_id=1
    )
    assert user.id is not None
    assert user.email == "test@example.com"
    assert user.hashed_password != "secretpassword"

    fetched = UserCRUD.get_user_by_email(db_session, "test@example.com")
    assert fetched is not None
    assert fetched.first_name == "Иван"
