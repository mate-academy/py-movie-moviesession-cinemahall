from django.db.models import QuerySet

from db.models import Movie


def get_movies(
    genres_ids: list[int] | None = None,
    actors_ids: list[int] | None = None
) -> QuerySet[Movie]:
    movie = Movie.objects.all()

    if genres_ids is not None and actors_ids is not None:
        result = movie.filter(genres__id__in=genres_ids,
                              actors__id__in=actors_ids)
        return result

    elif genres_ids is not None:
        result = movie.filter(genres__id__in=genres_ids)
        return result

    elif actors_ids is not None:
        result = movie.filter(actors__id__in=actors_ids)
        return result

    else:
        return movie


def get_movie_by_id(movie_id: int) -> Movie:
    movie = Movie.objects.get(id=movie_id)
    return movie


def create_movie(
        movie_title: str,
        movie_description: str,
        genres_ids: list[int] | None = None,
        actors_ids: list[int] | None = None
) -> None:
    movie = Movie.objects.create(
        title=movie_title,
        description=movie_description
    )
    if genres_ids is not None:
        movie.genres.add(*genres_ids)

    if actors_ids is not None:
        movie.actors.add(*actors_ids)
