from django.db.models import QuerySet

from db.models import Movie


def get_movies(genres_ids = None, actors_ids = None) -> QuerySet["Movie"]:
    movies = None
    if genres_ids is None:
        movies = Movie.objects.all()
    else:
        movies = Movie.objects.filter(genres__id__in=genres_ids)
    
    if actors_ids is not None:
        return movies.filter(actors__id__in=actors_ids)
    
    return movies


def get_movie_by_id(movie_id: int) -> Movie:
    return Movie.objects.get(id=movie_id)


def create_movie():
    pass