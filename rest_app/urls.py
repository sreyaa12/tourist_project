from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('create-destination/', views.create_destination, name='create_destination'),
    path('update-details/<int:id>/', views.update_details, name='update_details'),
    path('update-destination/<int:id>/', views.update_destination, name='update_destination'),
    path('fetch/<int:id>/', views.destination_fetch, name='destination_fetch'),
    path('destination_delete/<int:id>/', views.destination_delete, name='destination_delete'),

    path('create/', views.DestinationCreateView.as_view(), name='destination-create'),
    path('detail/<int:pk>/', views.DestinationDetailView.as_view(), name='destination-detail'),
    path('update/<int:pk>/', views.DestinationUpdateView.as_view(), name='destination-update'),
    path('delete/<int:pk>/', views.DestinationDeleteView.as_view(), name='delete-destination'),
    path('search/<str:Name>/', views.DestinationSearchViewSet.as_view(), name='destination-search'),
]
