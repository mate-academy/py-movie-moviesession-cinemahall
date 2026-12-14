from db.models import CinemaHall


def get_cinema_halls():
    return CinemaHall.objects.all()


def create_cinema_hall(name, rows, seats_in_row):
    return CinemaHall.objects.create(
        name=name,
        rows=rows,
        seats_in_row=seats_in_row,
    )
