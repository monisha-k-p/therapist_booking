from django.contrib import messages
from django.shortcuts import render, redirect, get_object_or_404
from .models import Therapist, Booking
from .forms import TherapistForm, PatientForm, BookingForm

# Home page - list therapists (optional mini list)
def home(request):
    therapists = Therapist.objects.all()[:3]  # show only first 3 on home
    return render(request, 'booking/home.html', {'therapists': therapists})

# Therapist list (for booking)
def therapist_list(request):
    therapists = Therapist.objects.all()
    return render(request, 'booking/therapist_list.html', {'therapists': therapists})

# Register therapist
def register_therapist(request):
    if request.method == 'POST':
        form = TherapistForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = TherapistForm()
    return render(request, 'booking/register_therapist.html', {'form': form})

# Register patient
def register_patient(request):
    if request.method == 'POST':
        form = PatientForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = PatientForm()
    return render(request, 'booking/register_patient.html', {'form': form})

# Book a therapist
from django.shortcuts import render, get_object_or_404
from .models import Therapist, Booking
from .forms import BookingForm

def book_therapist(request, therapist_id):
    therapist = get_object_or_404(Therapist, id=therapist_id)
    show_popup = False  # Flag for template

    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.therapist = therapist
            booking.save()
            show_popup = True  # Set flag to True after successful booking
            form = BookingForm()  # Reset form
    else:
        form = BookingForm()

    return render(request, 'booking/book_therapist.html', {
        'form': form,
        'therapist': therapist,
        'show_popup': show_popup
    })

# Booking list
def booking_list(request):
    bookings = Booking.objects.all().order_by('-appointment_date', '-appointment_time')
    return render(request, 'booking/booking_list.html', {'bookings': bookings})

def therapist_bookings(request, therapist_id):
    therapist = get_object_or_404(Therapist, id=therapist_id)
    bookings = Booking.objects.filter(therapist=therapist)

    context = {
        'therapist': therapist,
        'bookings': bookings
    }
    return render(request, 'booking/therapist_bookings.html', context)