from django.db import models


class Recipe(models.Model):
    id = models.IntegerField(primary_key=True)
    title = models.CharField(max_length=255)
    image = models.URLField(blank=True)

    def __str__(self):
        return self.title
