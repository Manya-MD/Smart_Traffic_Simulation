# models.py remains the same as the previous answer
from django.db import models
from django.urls import reverse
from django.core.validators import MinValueValidator

# Represents a physical intersection in the system (Managed by Admin)
class Intersection(models.Model):
    name = models.CharField(max_length=100, unique=True, help_text="e.g., Main St & 1st Ave")

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('intersection_detail', args=[str(self.id)])

# Represents a specific road/direction entering an intersection (Managed by Admin)
class Approach(models.Model):
    STATE_CHOICES = [
        ('RED', 'Red'),
        ('YELLOW', 'Yellow'),
        ('GREEN', 'Green'),
    ]
    intersection = models.ForeignKey(Intersection, on_delete=models.CASCADE, related_name='approaches')
    name = models.CharField(max_length=100, help_text="e.g., Northbound Main St, Eastbound 1st Ave")
    current_state = models.CharField(max_length=6, choices=STATE_CHOICES, default='RED') # State managed by user now
    is_emergency_override = models.BooleanField(default=False, help_text="Is an emergency vehicle overriding this approach?") # Managed by user

    class Meta:
        unique_together = ('intersection', 'name')
        ordering = ['intersection', 'name']

    def __str__(self):
        return f"{self.intersection.name} - {self.name} ({self.current_state})"

# Represents a vehicle in the simulation (Managed by User on main site)
class Vehicle(models.Model):
    TYPE_CHOICES = [
        ('CAR', 'Car'),
        ('BUS', 'Bus'),
        ('TRUCK', 'Truck'),
        ('EMERGENCY', 'Emergency Vehicle'),
    ]
    vehicle_type = models.CharField(max_length=10, choices=TYPE_CHOICES)
    current_approach = models.ForeignKey(Approach, on_delete=models.CASCADE, related_name='vehicles')
    added_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.get_vehicle_type_display()} on {self.current_approach.name}"

    class Meta:
        ordering = ['-added_at']