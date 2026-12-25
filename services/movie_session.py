from datetime import datetime

from django.db.models import QuerySet

from db.models import MovieSession


def create_movie_session(
        movie_show_time: datetime,
        movie_id: int,
        cinema_hall_id: int
) -> MovieSession | QuerySet:
    new_movie_session = MovieSession.objects.create(
        show_time=movie_show_time,
        cinema_hall_id=cinema_hall_id,
        movie_id=movie_id
    )
    return new_movie_session


def get_movies_sessions(
        session_date: str | None = None
) -> MovieSession | QuerySet:

    if session_date:
        date_to_find = datetime.strptime(session_date, "%Y-%m-%d").date()
        return MovieSession.objects.filter(
            show_time__date=date_to_find,
        )
    return MovieSession.objects.all()


def get_movie_session_by_id(movie_session_id: int) -> MovieSession | QuerySet:
    return MovieSession.objects.get(id=movie_session_id)


def update_movie_session(
        session_id: int,
        show_time: datetime | None = None,
        movie_id: int | None = None,
        cinema_hall_id: int | None = None
) -> None:

    updated_movie_session = MovieSession.objects.filter(id=session_id)
    if show_time:
        updated_movie_session.update(
            show_time=show_time,
        )
    if movie_id:
        updated_movie_session.update(
            movie_id=movie_id,
        )
    if cinema_hall_id:
        updated_movie_session.update(
            cinema_hall_id=cinema_hall_id,
        )


def delete_movie_session_by_id(session_id: int) -> None:
    MovieSession.objects.filter(id=session_id).delete()
