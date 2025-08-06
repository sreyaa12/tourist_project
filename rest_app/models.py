from django.db import models


class TouristDestination(models.Model):
    place_name = models.CharField(max_length=255)
    weather = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    district = models.CharField(max_length=100)
    google_map_link = models.URLField()
    image = models.ImageField(upload_to='destination_images/')
    description = models.TextField()

    def __str__(self):
        return self.place_name
