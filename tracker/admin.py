from django.contrib import admin
from .models import Bird, Location, Sighting


@admin.register(Bird)
class BirdAdmin(admin.ModelAdmin):
    list_display = ['common_name', 'species_name', 'family']
    search_fields = ['common_name', 'species_name', 'family']
    ordering = ['common_name']


@admin.register(Location)
class LocationAdmin(admin.ModelAdmin):
    list_display = ['name', 'latitude', 'longitude']
    search_fields = ['name']


@admin.register(Sighting)
class SightingAdmin(admin.ModelAdmin):
    list_display = ['bird', 'location', 'date', 'time', 'count', 'on_life_list']
    list_filter = ['on_life_list', 'location', 'date']
    search_fields = ['bird__common_name', 'bird__species_name', 'location__name', 'notes']
    ordering = ['-date', '-time']
