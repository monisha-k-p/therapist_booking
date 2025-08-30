from django import forms
from .models import Therapist, Patient, Booking

# Therapist registration form
class TherapistForm(forms.ModelForm):
    class Meta:
        model = Therapist
        fields = '__all__'

# Patient registration form
class PatientForm(forms.ModelForm):
    class Meta:
        model = Patient
        fields = '__all__'

# Booking form
class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ['therapist', 'patient', 'appointment_date', 'appointment_time', 'message', 'status']
        widgets = {
            'therapist': forms.Select(attrs={'class': 'form-control'}),  # Add this line
            'patient': forms.Select(attrs={'class': 'form-control'}),
            'appointment_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'appointment_time': forms.TimeInput(attrs={'type': 'time', 'class': 'form-control'}),
            'message': forms.Textarea(attrs={'class': 'form-control'}),
            'status': forms.Select(attrs={'class': 'form-control'}),
        }
