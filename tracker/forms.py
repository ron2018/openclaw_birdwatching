from django import forms
from .models import Bird, Location, Sighting

BS = {'class': 'form-control'}
BS_SELECT = {'class': 'form-select'}
BS_CHECK = {'class': 'form-check-input'}


class BirdForm(forms.ModelForm):
    class Meta:
        model = Bird
        fields = ['common_name', 'species_name', 'family', 'notes', 'photo']
        widgets = {
            'common_name': forms.TextInput(attrs=BS),
            'species_name': forms.TextInput(attrs=BS),
            'family': forms.TextInput(attrs=BS),
            'notes': forms.Textarea(attrs={**BS, 'rows': 3}),
        }


class LocationForm(forms.ModelForm):
    class Meta:
        model = Location
        fields = ['name', 'latitude', 'longitude', 'description']
        widgets = {
            'name': forms.TextInput(attrs=BS),
            'latitude': forms.NumberInput(attrs=BS),
            'longitude': forms.NumberInput(attrs=BS),
            'description': forms.Textarea(attrs={**BS, 'rows': 3}),
        }


class SightingForm(forms.ModelForm):
    class Meta:
        model = Sighting
        fields = ['bird', 'location', 'date', 'time', 'count', 'notes', 'on_life_list']
        widgets = {
            'bird': forms.Select(attrs=BS_SELECT),
            'location': forms.Select(attrs=BS_SELECT),
            'date': forms.DateInput(attrs={**BS, 'type': 'date'}),
            'time': forms.TimeInput(attrs={**BS, 'type': 'time'}),
            'count': forms.NumberInput(attrs=BS),
            'notes': forms.Textarea(attrs={**BS, 'rows': 3}),
            'on_life_list': forms.CheckboxInput(attrs=BS_CHECK),
        }
