from django.db import models


class Bird(models.Model):
    species_name = models.CharField(max_length=200, unique=True, help_text="Scientific name")
    common_name = models.CharField(max_length=200)
    family = models.CharField(max_length=200, blank=True)
    notes = models.TextField(blank=True)
    photo = models.ImageField(upload_to='birds/', blank=True, null=True)

    class Meta:
        ordering = ['common_name']

    def __str__(self):
        return f"{self.common_name} ({self.species_name})"


class Location(models.Model):
    name = models.CharField(max_length=200)
    latitude = models.FloatField(blank=True, null=True)
    longitude = models.FloatField(blank=True, null=True)
    description = models.TextField(blank=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.name


class Sighting(models.Model):
    bird = models.ForeignKey(Bird, on_delete=models.CASCADE, related_name='sightings')
    location = models.ForeignKey(Location, on_delete=models.SET_NULL, null=True, blank=True, related_name='sightings')
    date = models.DateField()
    time = models.TimeField(blank=True, null=True)
    count = models.PositiveIntegerField(default=1)
    notes = models.TextField(blank=True)
    on_life_list = models.BooleanField(default=True, help_text="Count this as a life list sighting")

    class Meta:
        ordering = ['-date', '-time']

    def __str__(self):
        return f"{self.bird.common_name} @ {self.location} on {self.date}"
