import requests
from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import TouristDestinationForm
from .models import TouristDestination
from .serializers import TouristDestinationSerializer

from rest_framework import generics
from rest_framework.permissions import AllowAny


class DestinationCreateView(generics.ListCreateAPIView):
    queryset = TouristDestination.objects.all()
    serializer_class = TouristDestinationSerializer
    permission_classes = [AllowAny]


class DestinationDetailView(generics.RetrieveAPIView):
    queryset = TouristDestination.objects.all()
    serializer_class = TouristDestinationSerializer


class DestinationUpdateView(generics.RetrieveUpdateAPIView):
    queryset = TouristDestination.objects.all()
    serializer_class = TouristDestinationSerializer


class DestinationDeleteView(generics.DestroyAPIView):
    queryset = TouristDestination.objects.all()
    serializer_class = TouristDestinationSerializer


class DestinationSearchViewSet(generics.ListAPIView):
    serializer_class = TouristDestinationSerializer

    def get_queryset(self):
        place_name = self.kwargs.get('Name')
        return TouristDestination.objects.filter(place_name__icontains=place_name)



def create_destination(request):
    if request.method == 'POST':
        form = TouristDestinationForm(request.POST, request.FILES)
        if form.is_valid():
            try:

                form.save()


                api_url = 'http://127.0.0.1:8000/create/'
                data = form.cleaned_data
                files = {'image': request.FILES['image']} if 'image' in request.FILES else None

                response = requests.post(api_url, data=data, files=files)

                if response.status_code == 201:
                    messages.success(request, 'Destination added successfully.')
                else:
                    messages.warning(request, f'Destination saved locally, but API sync failed. Status: {response.status_code}')

                return redirect('index')

            except requests.RequestException as e:
                messages.error(request, f'API Request Error: {str(e)}')
        else:
            messages.error(request, 'Form is invalid.')
    else:
        form = TouristDestinationForm()

    return render(request, 'create_destination.html', {'form': form})

def update_details(request, id):
    api_url = f'http://127.0.0.1:8000/detail/{id}/'  # REST API endpoint to fetch destination details

    try:
        response = requests.get(api_url)
        if response.status_code == 200:
            data = response.json()
            description_lines = data['description'].split('.')  # Split description for display
            return render(request, 'update_details.html', {
                'destination': data,
                'details': description_lines,
            })
        else:
            messages.error(request, f'Failed to fetch destination. Status: {response.status_code}')
    except requests.RequestException as e:
        messages.error(request, f'API Request Error: {str(e)}')

    return render(request, 'update_details.html', {
        'destination': None,
        'details': [],
    })


def update_destination(request, id):
    api_url = f'http://127.0.0.1:8000/update/{id}/'

    if request.method == 'POST':
        data = {
            'place_name': request.POST['place_name'],
            'weather': request.POST['weather'],
            'state': request.POST['state'],
            'district': request.POST['district'],
            'google_map_link': request.POST['google_map_link'],
            'description': request.POST['description'],
        }

        files = {'image': request.FILES['image']} if 'image' in request.FILES else None

        try:
            response = requests.put(api_url, data=data, files=files)
            if response.status_code == 200:
                messages.success(request, "Destination updated successfully.")
                return redirect('/')
            else:
                messages.error(request, f"Update failed. Status code: {response.status_code}")
        except requests.RequestException as e:
            messages.error(request, f"Request error: {str(e)}")

    try:
        get_response = requests.get(f'http://127.0.0.1:8000/detail/{id}/')
        if get_response.status_code == 200:
            destination = get_response.json()
            return render(request, 'update_destination.html', {'destination': destination})
        else:
            messages.error(request, "Destination not found.")
    except requests.RequestException as e:
        messages.error(request, f"Fetch error: {str(e)}")

    return redirect('/')


def index(request):
    if request.method == 'POST':
        search = request.POST.get('search', '')
        api_url = f'http://127.0.0.1:8000/search/{search}/'

        try:
            response = requests.get(api_url)
            data = response.json() if response.status_code == 200 else None
        except requests.RequestException:
            data = None

        return render(request, 'index.html', {'data': data})

    api_url = 'http://127.0.0.1:8000/create/'
    try:
        response = requests.get(api_url)
        if response.status_code == 200:
            data = response.json()
            return render(request, 'index.html', {'data': data})
        return render(request, 'index.html', {'error_message': f'API Error: {response.status_code}'})
    except requests.RequestException as e:
        return render(request, 'index.html', {'error_message': f'Request Error: {str(e)}'})


def destination_fetch(request, id):
    api_url = f'http://127.0.0.1:8000/detail/{id}/'
    response = requests.get(api_url)
    if response.status_code == 200:
        data = response.json()
        description_lines = data['description'].split('.') if 'description' in data else []
        return render(request, 'destination_fetch.html', {'destination': data, 'description_lines': description_lines})
    return render(request, 'destination_fetch.html', {'error': 'Destination not found'})


def destination_delete(request, id):
    api_url = f'http://127.0.0.1:8000/delete/{id}/'
    if request.method == 'POST':
        try:
            response = requests.delete(api_url)
            if response.status_code in [200, 204]:
                messages.success(request, f'Destination {id} deleted successfully.')
            else:
                messages.error(request, f'Failed to delete. Status code: {response.status_code}')
        except requests.RequestException as e:
            messages.error(request, f'API error: {str(e)}')

        return redirect('/')

    return render(request, 'destination_delete.html', {'id': id})
