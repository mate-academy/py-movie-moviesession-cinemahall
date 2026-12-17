from django.db.models import QuerySet

from db.models import Movie


def get_movies(
    actors_ids: list[int] | None = None,
    genres_ids: list[int] | None = None,
) -> QuerySet:
    movies = Movie.objects.all()

    if actors_ids is not None:
        movies = movies.filter(actors__id__in=actors_ids)
    if genres_ids is not None:
        movies = movies.filter(genres__id__in=genres_ids)
    return movies.distinct()


def get_movie_by_id(movie_id: int) -> Movie | None:
    return Movie.objects.filter(id=movie_id).first()


def create_movie(
    movie_title: str,
    movie_description: str,
    actors_ids: list[int] | None = None,
    genres_ids: list[int] | None = None,
) -> None:
    movie = Movie.objects.create(
        title=movie_title,
        description=movie_description,
    )
    if actors_ids is not None:
        movie.actors.set(actors_ids)
    if genres_ids is not None:
        movie.genres.set(genres_ids)
