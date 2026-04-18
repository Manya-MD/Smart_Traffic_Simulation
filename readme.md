# Django Smart Traffic Management System Demo

## 1. Project Overview

This project is a medium-level demonstration application built using the Django framework. Its primary goal is to simulate a basic Smart Traffic Management System, focusing on user interaction for dynamic control. It serves as an example of how Django can be used to model real-world concepts and incorporate software design patterns in a web application context.

The simulation allows users to:
*   View different traffic intersections and the distinct approaches (roads) leading into them.
*   See the current traffic light state (Red/Yellow/Green) for each approach.
*   **Manually change the traffic light state** for any individual approach directly on the main website.
*   **Simulate an emergency vehicle approaching** on a specific road, which automatically sets that approach to Green and all other approaches at the intersection to Red.
*   **Clear an emergency situation**, which resets all approaches at the intersection to Red.
*   **Add simulated vehicles** (Cars, Buses, Trucks) in specified quantities to individual approaches.

This project specifically demonstrates simplified implementations of the following design patterns:
*   **Factory Method:** Used conceptually when creating different types of vehicles (Car, Bus, Truck) via the 'Add Vehicles' form on the main site.
*   **Observer Pattern:** Simulated when the 'Trigger Emergency' action for one approach (subject) notifies and updates the state of all other approaches (observers) at the same intersection.
*   **State Pattern:** Represented by the ability for the user to explicitly change and manage the `current_state` (Red, Yellow, Green) of each `Approach` object via buttons on the main interface.
*   **Singleton Pattern:** The concept is reflected in how the single Django application instance, coordinated by its views and interacting with the central database, manages the state and logic for *all* intersections and traffic lights, acting as a central controller.

## 2. How It Works (User Flow)

1.  **Initial Setup (Admin Only):** Before using the main interface, an administrator **must** use the Django Admin backend (`/admin/`) for minimal setup:
    *   Log in to `/admin/` with superuser credentials.
    *   Create one or more `Intersection` objects (e.g., "Main St & Parker Ave").
    *   While editing an Intersection in the admin, add `Approach` objects associated with it. Simply provide a name for each approach (e.g., "Northbound Main St", "Eastbound Parker Ave", "Southbound Main St", "Westbound Parker Ave"). **Do NOT set traffic light states in the admin.**

2.  **Viewing Intersections (`/`):** Navigate to the home page (`/`). This page lists all the `Intersections` created in the admin panel.

3.  **Viewing Intersection Details & Interaction (`/intersection/<id>/`):** Click on an intersection name from the list. This takes you to the detail page for that specific intersection. On this page, approaches are displayed in a compact grid layout:
    *   For **each approach**, you will see a dedicated box containing:
        *   The approach's name (e.g., "Northbound Main St").
        *   Its **current traffic light state** (e.g., "State: RED").
        *   **State Change Buttons:** Clickable buttons ("Red", "Yellow", "Green") to manually change the light state *for that specific approach*. The corresponding button might be disabled if it reflects the current state.
        *   **Emergency Controls:**
            *   A "Trigger Emergency" button. Clicking this sets the *current* approach to Green and *all other approaches* at this intersection to Red. The approach box will be highlighted to indicate the override.
            *   If an emergency is active for *any* approach at this intersection, a "Clear Emergency" button appears (typically on the approach that triggered it, but clicking it resets *all* approaches). Clicking this sets *all approaches* at the intersection back to Red and removes the override highlight.
        *   **Vehicle List:** A scrollable list showing the types of vehicles currently simulated on *this* approach and when they were added.
        *   **Clear Vehicles Button:** A small button to remove all simulated vehicles from *this* approach.
        *   **Add Vehicles Form:** A simple form to select a vehicle type (Car, Bus, Truck), enter a quantity, and click "Add" to add those vehicles to *this specific approach*.

## 3. Running the Project Locally

Follow these steps precisely to set up and run the project on your machine.

1.  **Get the Code:**
    *   If using Git, clone the repository:
        ```bash
        git clone <your-repo-url>
        cd smart_traffic_project
        ```
    *   Otherwise, ensure you have the `smart_traffic_project` folder containing `manage.py` and the `traffic` app folder.

2.  **Navigate to Project Directory:**
    Make sure your terminal is in the main project directory (the one containing `manage.py`):
    ```bash
    cd path/to/smart_traffic_project
    ```

3.  **Create Virtual Environment:**
    It's crucial to use a virtual environment to isolate project dependencies.
    *   On macOS/Linux:
        ```bash
        python3 -m venv env
        ```
    *   On Windows:
        ```bash
        python -m venv env
        ```
    *(This creates a folder named `env`)*

4.  **Activate Virtual Environment:**
    *   On macOS/Linux:
        ```bash
        source env/bin/activate
        ```
    *   On Windows:
        ```bash
        .\env\Scripts\activate
        ```
    *(Your terminal prompt should now indicate the active environment, often with `(env)`)*

5.  **Install Dependencies:**
    Install Django (and generate `requirements.txt` if sharing).
    ```bash
    pip install django
    # Optional: Create requirements file for sharing
    # pip freeze > requirements.txt
    # If receiving project with requirements.txt, run: pip install -r requirements.txt
    ```

6.  **Set up Database (Migrations):**
    These commands create the database tables based on the models defined in `traffic/models.py`. **If you modified models significantly (like in recent updates), delete the old `db.sqlite3` file and files inside `traffic/migrations/` (except `__init__.py`) before running these.**
    *   Prepare the migration files for the `traffic` app:
        ```bash
        python manage.py makemigrations traffic
        ```
    *   Apply the migrations to create/update the database schema:
        ```bash
        python manage.py migrate
        ```

7.  **Create Admin Superuser:**
    You need an admin account to log into the Django admin interface (`/admin/`) to add intersections and approaches.
    ```bash
    python manage.py createsuperuser
    ```
    Follow the prompts (username, email optional, password). Remember these credentials!

8.  **Run the Development Server:**
    Start the Django development server:
    ```bash
    python manage.py runserver
    ```

9.  **Access the Application:**
    Open your web browser and navigate to the following URLs:
    *   **Admin Interface (Setup First!):** `http://127.0.0.1:8000/admin/` (Log in using the superuser credentials. Add at least one `Intersection` and add `Approach` names to it.)
    *   **Main Application:** `http://127.0.0.1:8000/` (View intersections, then click one to interact).

## 4. Key Project File Explanations

This section describes the purpose of the essential files *created or modified* for this specific version of the project.

*   **`manage.py`**:
    *   (Django Default) Command-line utility for tasks like running the server, migrations, etc.

*   **`smart_traffic_project/settings.py`**:
    *   (Modified) Main project configuration. Ensure `'traffic'` is in `INSTALLED_APPS`. Configures database (default `db.sqlite3`), templates location.

*   **`smart_traffic_project/urls.py`**:
    *   (Modified) Project-level URL routing. Includes URLs from the `traffic` app using `include('traffic.urls')`. Directs `/admin/` requests to the admin site.

*   **`traffic/`** (Application Directory):
    *   **`models.py`**: Defines the database structure:
        *   `Intersection`: Represents the intersection itself (e.g., name). Managed via Admin.
        *   `Approach`: Represents a road entering an intersection (e.g., name, link to Intersection). Contains `current_state` (Red/Yellow/Green) and `is_emergency_override` (Boolean) fields, now managed by the user via the main site.
        *   `Vehicle`: Represents simulated vehicles (e.g., type like Car/Bus/Truck), linked to a specific `Approach`. Created by the user via the main site.
    *   **`views.py`**: Contains the logic for handling web requests:
        *   `intersection_list`: Displays all intersections.
        *   `intersection_detail`: Displays a single intersection with all its approaches laid out compactly. Handles POST requests for: changing an approach's state, triggering an emergency (setting target Green, others Red), clearing an emergency (setting all Red), and adding vehicles to a specific approach. Passes necessary data (approaches, forms, state choices) to the template.
        *   `clear_vehicles`: Handles POST requests to delete all vehicles from a specific approach.
    *   **`urls.py`**: Maps URLs specific to the `traffic` app to their view functions (e.g., `/`, `/intersection/<id>/`, `/approach/<id>/clear_vehicles/`). Note that state changes and emergency actions are handled via POST requests to the `intersection_detail` URL.
    *   **`admin.py`**: Configures the Django Admin interface. Uses `IntersectionAdmin` with `ApproachInline` to allow adding/editing Intersection names and adding Approach names directly within the Intersection admin page. **Crucially, state/emergency fields are removed from the admin view.** `VehicleAdmin` provides basic viewing/filtering of vehicles in admin.
    *   **`forms.py`**: Defines `AddVehiclesForm` used on the main site's `intersection_detail` page for selecting vehicle type (Car/Bus/Truck) and quantity.
    *   **`templates/`**: (Assuming you moved templates to project level) Contains HTML files.
        *   **`base.html`**: Base structure and CSS, including styles for the CSS Grid layout (`.approaches-container`, `.approach`) for compact display.
        *   **`intersection_list.html`**: Simple page listing intersections from the database.
        *   **`intersection_detail.html`**: Complex template displaying intersection name. Uses a loop within `.approaches-container` to render each `.approach` box. Inside each box, it shows state, provides forms/buttons for state change, emergency trigger/clear, vehicle list, vehicle clearing, and the add vehicle form. Uses the `{% load template_tags %}` and the `get_item` filter.
    *   **`templatetags/`**: Directory containing custom template filters/tags.
        *   **`__init__.py`**: Makes the directory a Python package.
        *   **`template_tags.py`**: Defines the custom `get_item` filter used in `intersection_detail.html` to safely access items from the `add_vehicle_forms` dictionary using a variable key (`approach.id`).

## 5. Design Pattern Simulation Summary

*   **Factory Method:** Simulated in `views.py` (`intersection_detail` POST handling for 'add_vehicle') where `Vehicle` objects of different types (Car, Bus, Truck) are created based on user input from the `AddVehiclesForm`.
*   **Observer Pattern:** Simulated in `views.py` (`trigger_emergency` logic). The action on one `Approach` (subject) triggers updates (state change to Red) on all other related `Approach` objects (observers) at the same `Intersection`.
*   **State Pattern:** Directly represented by the `current_state` field in the `Approach` model. The `intersection_detail` view in `views.py` allows the *user* to transition the `Approach` between defined states (RED, YELLOW, GREEN) via button clicks, managing the state transitions.
*   **Singleton Pattern:** Embodied by the overall Django application structure. The views act as centralized handlers for requests related to *any* intersection, interacting with the single database source of truth, thus providing a single point of control for the simulated traffic system's state.