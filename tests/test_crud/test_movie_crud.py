from app.crud.movie import MovieCRUD

def test_get_movies_list_and_sort(db_session):
    movies = MovieCRUD.get_movies(db_session)
    assert len(movies) == 2

    new_movies = MovieCRUD.get_movies(db_session, page=1, status="new")
    assert new_movies[0].year == 2014
    assert new_movies[1].year == 1999
