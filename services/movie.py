from db.models import Movie


def get_movies(genres_ids=None, actors_ids=None):
    movies = Movie.objects.all()

    if genres_ids:
        movies = movies.filter(genres__id__in=genres_ids)

    if actors_ids:
        movies = movies.filter(actors__id__in=actors_ids)

    return movies.distinct()


def get_movie(movie_id):
    return Movie.objects.get(id=movie_id)


def create_movie(title, description, actors_ids, genres_ids):
    movie = Movie.objects.create(
        title=title,
        description=description,
    )

    movie.actors.set(actors_ids)
    movie.genres.set(genres_ids)

    return movie
