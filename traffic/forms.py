# forms.py remains the same as the previous answer
from django import forms
from .models import Vehicle # No models needed unless for ModelChoiceField etc.

class AddVehiclesForm(forms.Form):
    VEHICLE_TYPE_CHOICES_USER = [
        ('CAR', 'Car'),
        ('BUS', 'Bus'),
        ('TRUCK', 'Truck'),
    ]
    vehicle_type = forms.ChoiceField(choices=VEHICLE_TYPE_CHOICES_USER, label="Vehicle Type")
    quantity = forms.IntegerField(min_value=1, initial=1, label="How many?")