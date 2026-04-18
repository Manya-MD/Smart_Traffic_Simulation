# smart_traffic_project/traffic/views.py

from django.shortcuts import render, get_object_or_404, redirect
from django.views.decorators.http import require_POST
from .models import Intersection, Approach, Vehicle
from .forms import AddVehiclesForm
from django.http import HttpResponseBadRequest # For handling bad requests
# Optional: Import Django messages framework if you want to show feedback
# from django.contrib import messages

def intersection_list(request):
    """
    Displays a list of all intersections.
    """
    intersections = Intersection.objects.prefetch_related('approaches').all()
    context = {'intersections': intersections}
    # Assuming templates are directly in project 'templates/' folder
    return render(request, 'intersection_list.html', context)

def intersection_detail(request, intersection_id):
    """
    Displays details for a specific intersection, including approaches,
    vehicles, and handles user interactions (change state, emergency, add vehicles).
    """
    intersection = get_object_or_404(
        Intersection.objects.prefetch_related('approaches__vehicles'),
        pk=intersection_id
    )
    approaches = intersection.approaches.all() # Get all approaches for this intersection

    # Initialize forms for adding vehicles for each approach
    # This dictionary holds a form instance for each approach ID
    add_vehicle_forms = {approach.id: AddVehiclesForm() for approach in approaches}

    if request.method == 'POST':
        # Process form submissions or button clicks
        action = request.POST.get('action')
        approach_id_str = request.POST.get('approach_id') # Get approach_id as string

        # Basic validation: ensure action and approach_id are present for most actions
        if action and approach_id_str:
            try:
                approach_id = int(approach_id_str)
                # Fetch the specific approach related to the action
                approach = get_object_or_404(Approach, pk=approach_id, intersection=intersection)
            except (ValueError, Approach.DoesNotExist):
                 # Handle cases where approach_id is invalid or doesn't belong to this intersection
                 # messages.error(request, "Invalid approach specified.") # Optional feedback
                 return redirect('intersection_detail', intersection_id=intersection.id)

            # --- Handle Emergency Trigger ---
            if action == 'trigger_emergency':
                # 1. Set the target approach (where emergency vehicle is) to GREEN
                approach.current_state = 'GREEN'
                approach.is_emergency_override = True
                approach.save() # Save this specific approach

                # 2. Get all OTHER approaches at the SAME intersection
                other_approaches = intersection.approaches.exclude(pk=approach.id)

                # 3. Set all OTHER approaches to RED and ensure override is False
                other_approaches.update(current_state='RED', is_emergency_override=False)

                # Optional: Add a success message
                # messages.success(request, f"Emergency override activated for {approach.name}. Other approaches set to RED.")
                return redirect('intersection_detail', intersection_id=intersection.id)

            # --- Handle Emergency Clear (Option B: Reset All) ---
            elif action == 'clear_emergency':
                # Reset ALL approaches at the intersection to RED and clear override flag
                all_approaches_at_intersection = intersection.approaches.all()
                all_approaches_at_intersection.update(current_state='RED', is_emergency_override=False)

                # Optional: Add a success message
                # messages.info(request, f"Emergency override cleared for intersection {intersection.name}. All approaches reset to RED.")
                return redirect('intersection_detail', intersection_id=intersection.id)

            # --- Handle Adding Vehicles ---
            elif action == 'add_vehicle':
                form = AddVehiclesForm(request.POST)
                if form.is_valid():
                    vehicle_type = form.cleaned_data['vehicle_type']
                    quantity = form.cleaned_data['quantity']

                    # Create the specified number of vehicles for the specific approach
                    vehicles_to_create = [
                        Vehicle(vehicle_type=vehicle_type, current_approach=approach)
                        for _ in range(quantity)
                    ]
                    Vehicle.objects.bulk_create(vehicles_to_create) # Efficiently creates multiple objects

                    # Optional: Add a success message
                    # messages.success(request, f"Added {quantity} {vehicle_type}(s) to {approach.name}.")
                    return redirect('intersection_detail', intersection_id=intersection.id)
                else:
                    # If form is invalid, store it back in the dictionary
                    # so the template can display the errors for the correct approach
                    add_vehicle_forms[approach.id] = form
                    # Optional: Add an error message
                    # messages.error(request, f"Failed to add vehicles to {approach.name}. Please check the form.")
                    # Re-render the page below, don't redirect here

            # --- Handle Manual State Change ---
            elif action == 'change_state':
                new_state = request.POST.get('new_state')
                valid_states = [choice[0] for choice in Approach.STATE_CHOICES]

                if new_state in valid_states:
                    approach.current_state = new_state
                    # Manual state change should always clear the emergency override flag for that specific approach
                    approach.is_emergency_override = False
                    approach.save()
                    # Optional: Add a success message
                    # messages.success(request, f"State for {approach.name} changed to {approach.get_current_state_display()}.")
                    return redirect('intersection_detail', intersection_id=intersection.id)
                else:
                    # Handle case where invalid state was somehow submitted
                    # messages.error(request, "Invalid state provided for state change.")
                    return HttpResponseBadRequest("Invalid state provided.")

        # --- If POST but action/approach_id missing or invalid for the above checks ---
        # (This part might not be strictly necessary depending on form structure,
        # but good for robustness if other POSTs could occur)
        # else:
             # Optional: Add a generic error message
             # messages.error(request, "An unexpected error occurred with your request.")
             # pass # Let it fall through to render the template again

    # --- Prepare context for rendering (GET request or POST with form errors) ---
    context = {
        'intersection': intersection,
        'approaches': approaches, # Pass the queryset of approaches
        'add_vehicle_forms': add_vehicle_forms, # Pass dict of forms (might contain errors from POST)
        'state_choices': Approach.STATE_CHOICES # Pass choices for state change buttons
    }
    return render(request, 'intersection_detail.html', context)


@require_POST # Ensures this view only accepts POST requests
def clear_vehicles(request, approach_id):
    """
    Removes all vehicles associated with a specific approach.
    """
    # Use get_object_or_404 to handle cases where the approach doesn't exist
    approach = get_object_or_404(Approach, pk=approach_id)
    # Delete all vehicles linked to this approach
    deleted_count, _ = approach.vehicles.all().delete() # delete() returns count and types deleted

    # Optional: Add a success message
    # messages.success(request, f"Cleared {deleted_count} vehicle(s) from {approach.name}.")

    # Redirect back to the detail page of the approach's intersection
    return redirect('intersection_detail', intersection_id=approach.intersection.id)