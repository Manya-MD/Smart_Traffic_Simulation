from django.contrib import admin
from .models import Intersection, Approach, Vehicle

class ApproachInline(admin.TabularInline):
    model = Approach
    extra = 1
    # *** REMOVED current_state and is_emergency_override from here ***
    fields = ('name',) # Admin only manages the name of the approach

class IntersectionAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)
    inlines = [ApproachInline]

admin.site.register(Intersection, IntersectionAdmin)


#the below section is commented out by prerana 
#use this section if adding vehicles is required in the admin panel
# @admin.register(Vehicle)
# class VehicleAdmin(admin.ModelAdmin):
#     list_display = ('vehicle_type', 'current_approach', 'added_at')
#     list_filter = ('vehicle_type', 'current_approach__intersection', 'current_approach')
#     search_fields = ('current_approach__name', 'current_approach__intersection__name')
#     readonly_fields = ('added_at',)