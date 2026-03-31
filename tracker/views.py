from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Count, Q
from .models import Bird, Location, Sighting
from .forms import SightingForm, BirdForm, LocationForm


def dashboard(request):
    total_species = Sighting.objects.filter(on_life_list=True).values('bird').distinct().count()
    total_sightings = Sighting.objects.count()
    recent_sightings = Sighting.objects.select_related('bird', 'location').order_by('-date', '-time')[:5]
    top_locations = (Location.objects.annotate(sighting_count=Count('sightings'))
                     .order_by('-sighting_count')[:5])
    return render(request, 'tracker/dashboard.html', {
        'total_species': total_species,
        'total_sightings': total_sightings,
        'recent_sightings': recent_sightings,
        'top_locations': top_locations,
    })


def life_list(request):
    birds = (Bird.objects.filter(sightings__on_life_list=True)
             .annotate(sighting_count=Count('sightings'))
             .order_by('common_name').distinct())
    return render(request, 'tracker/life_list.html', {'birds': birds})


def sighting_list(request):
    sightings = Sighting.objects.select_related('bird', 'location').all()
    q = request.GET.get('q', '')
    if q:
        sightings = sightings.filter(
            Q(bird__common_name__icontains=q) |
            Q(bird__species_name__icontains=q) |
            Q(location__name__icontains=q)
        )
    return render(request, 'tracker/sighting_list.html', {'sightings': sightings, 'q': q})


@login_required
def sighting_add(request):
    form = SightingForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Sighting added!')
        return redirect('sighting_list')
    return render(request, 'tracker/form.html', {'form': form, 'title': 'Log a Sighting'})


@login_required
def sighting_edit(request, pk):
    sighting = get_object_or_404(Sighting, pk=pk)
    form = SightingForm(request.POST or None, instance=sighting)
    if form.is_valid():
        form.save()
        messages.success(request, 'Sighting updated!')
        return redirect('sighting_list')
    return render(request, 'tracker/form.html', {'form': form, 'title': 'Edit Sighting'})


@login_required
def sighting_delete(request, pk):
    sighting = get_object_or_404(Sighting, pk=pk)
    if request.method == 'POST':
        sighting.delete()
        messages.success(request, 'Sighting deleted.')
        return redirect('sighting_list')
    return render(request, 'tracker/confirm_delete.html', {'obj': sighting, 'title': 'Delete Sighting'})


@login_required
def bird_add(request):
    form = BirdForm(request.POST or None, request.FILES or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Bird added!')
        return redirect('life_list')
    return render(request, 'tracker/form.html', {'form': form, 'title': 'Add Bird'})


@login_required
def bird_edit(request, pk):
    bird = get_object_or_404(Bird, pk=pk)
    form = BirdForm(request.POST or None, request.FILES or None, instance=bird)
    if form.is_valid():
        form.save()
        messages.success(request, 'Bird updated!')
        return redirect('life_list')
    return render(request, 'tracker/form.html', {'form': form, 'title': 'Edit Bird'})


@login_required
def location_list(request):
    locations = Location.objects.annotate(sighting_count=Count('sightings')).order_by('name')
    return render(request, 'tracker/location_list.html', {'locations': locations})


@login_required
def location_add(request):
    form = LocationForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Location added!')
        return redirect('location_list')
    return render(request, 'tracker/form.html', {'form': form, 'title': 'Add Location'})


@login_required
def location_edit(request, pk):
    location = get_object_or_404(Location, pk=pk)
    form = LocationForm(request.POST or None, instance=location)
    if form.is_valid():
        form.save()
        messages.success(request, 'Location updated!')
        return redirect('location_list')
    return render(request, 'tracker/form.html', {'form': form, 'title': 'Edit Location'})
