from db.models import MovieSession
from django.db.models import QuerySet


def create_movie_session(
        movie_show_time: int,
        movie_id: int,
        cinema_hall_id: int) -> QuerySet[MovieSession]:
    return MovieSession.objects.create(
        show_time=movie_show_time,
        cinema_hall_id=cinema_hall_id,
        movie_id=movie_id,
    )


def get_movies_sessions(session_date: int = None) -> QuerySet[MovieSession]:
    session = MovieSession.objects.all()
    if session_date:
        session = session.filter(show_time__date=session_date)

    return session


def get_movie_session_by_id(movie_session_id: int) -> QuerySet[MovieSession]:
    return MovieSession.objects.get(id=movie_session_id)


def update_movie_session(
        session_id: int,
        show_time: int = None,
        movie_id: int = None,
        cinema_hall_id: int = None) -> None:
    show = MovieSession.objects.get(id=session_id)
    if show_time is not None:
        show.show_time = show_time
    if movie_id is not None:
        show.movie_id = movie_id
    if cinema_hall_id is not None:
        show.cinema_hall_id = cinema_hall_id

    show.save()


def delete_movie_session_by_id(session_id: int) -> None:
    session = MovieSession.objects.get(id=session_id)
    session.delete()
