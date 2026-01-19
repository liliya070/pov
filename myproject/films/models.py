from django.db import models

class Film(models.Model):

    # Модель фильма с базовыми полями

    title = models.CharField(max_length=200)        # название

    director = models.CharField(max_length=200)     # режиссер

    genre = models.CharField(max_length=100)        # жанр (можно заменить ForeignKey)

    year = models.PositiveIntegerField()            # год выхода

    rating = models.DecimalField(max_digits=3, decimal_places=1)  # рейтинг 0.0-10.0

    duration = models.PositiveIntegerField()        # длительность в минутах



    def __str__(self):

        return f"{self.title} ({self.year})"
