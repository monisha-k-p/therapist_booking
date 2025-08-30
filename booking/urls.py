from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    # Register
    path('register-therapist/', views.register_therapist, name='register_therapist'),
    path('register-patient/', views.register_patient, name='register_patient'),

    # Therapists
    path('therapists/', views.therapist_list, name='therapist_list'),
    path('book/<int:therapist_id>/', views.book_therapist, name='book_therapist'),

    # Bookings
    path('bookings/', views.booking_list, name='booking_list'),

     path('therapist/<int:therapist_id>/bookings/', views.therapist_bookings, name='therapist_bookings'),
]
