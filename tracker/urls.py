from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('life-list/', views.life_list, name='life_list'),
    path('sightings/', views.sighting_list, name='sighting_list'),
    path('sightings/add/', views.sighting_add, name='sighting_add'),
    path('sightings/<int:pk>/edit/', views.sighting_edit, name='sighting_edit'),
    path('sightings/<int:pk>/delete/', views.sighting_delete, name='sighting_delete'),
    path('birds/add/', views.bird_add, name='bird_add'),
    path('birds/<int:pk>/edit/', views.bird_edit, name='bird_edit'),
    path('locations/', views.location_list, name='location_list'),
    path('locations/add/', views.location_add, name='location_add'),
    path('locations/<int:pk>/edit/', views.location_edit, name='location_edit'),
]
