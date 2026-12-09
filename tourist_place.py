import customtkinter as ctk
import theme
from tkinter import messagebox
from datetime import datetime

from database import connect_database
import trip_rules
from date_picker import DatePicker
from payment import payment_page


# =========================================================
# TOURIST PLACE PAGE
# =========================================================

def tourist_place_page(booking_id, parent):

    parent.withdraw()

    tourist_window = ctk.CTkToplevel(parent)

    tourist_window.title("Tourist Place Details")

    # Open maximized
    tourist_window.state("zoomed")

    # Keep the window resizable
    tourist_window.resizable(True, True)

    # =====================================================
    # TITLE
    # =====================================================

    title = ctk.CTkLabel(
        tourist_window,
        text="TOURIST PLACE DETAILS",
        font=(theme.FONT, 28, "bold"),
        text_color=theme.PRIMARY_DARK
    )

    title.pack(pady=20)

    # =====================================================
    # INFORMATION
    # =====================================================

    info_label = ctk.CTkLabel(
        tourist_window,
        text="Select a tourist place based on your destination.",
        font=(theme.FONT, 15)
    )

    info_label.pack(pady=5)

    # =====================================================
    # VARIABLES
    # =====================================================

    place_data = {}

    # =====================================================
    # PLACE NAME
    # =====================================================

    place_label = ctk.CTkLabel(
        tourist_window,
        text="TOURIST PLACE",
        font=(theme.FONT, 18, "bold"),
        text_color=theme.PRIMARY_DARK
    )

    place_label.pack(pady=(20, 5))

    place_name = ctk.CTkComboBox(
        tourist_window,
        values=["Loading..."],
        width=350
    )

    place_name.set("Select Place")
    place_name.pack(pady=8)

    # =====================================================
    # GUIDE REQUIRED
    # =====================================================

    guide_required_label = ctk.CTkLabel(
        tourist_window,
        text="GUIDE REQUIRED",
        font=(theme.FONT, 18, "bold"),
        text_color=theme.PRIMARY_DARK
    )

    guide_required_label.pack(pady=(15, 5))

    guide_required = ctk.CTkComboBox(
        tourist_window,
        values=["Yes", "No"],
        width=350
    )

    guide_required.set("Select Yes / No")
    guide_required.pack(pady=8)

    # =====================================================
    # GUIDE NAME
    # =====================================================

    guide_name_label = ctk.CTkLabel(
        tourist_window,
        text="GUIDE NAME",
        font=(theme.FONT, 18, "bold"),
        text_color=theme.PRIMARY_DARK
    )

    guide_name_label.pack(pady=(15, 5))

    guide_name = ctk.CTkComboBox(
        tourist_window,
        values=[
            "Select Guide"
        ],
        width=350
    )

    guide_name.set("Select Guide")
    guide_name.pack(pady=8)

    # =====================================================
    # GUIDE LIST
    # =====================================================

    guide_names = [
        "Arjun",
        "Rahul",
        "Priya",
        "Ananya",
        "Vikram"
    ]

    # =====================================================
    # VISIT DATE
    # =====================================================

    visit_date_label = ctk.CTkLabel(
        tourist_window,
        text="VISIT DATE",
        font=(theme.FONT, 18, "bold"),
        text_color=theme.PRIMARY_DARK
    )

    visit_date_label.pack(pady=(15, 5))

    trip_win = trip_rules.trip_window(booking_id)

    visit_date = DatePicker(
        tourist_window,
        placeholder="Visit Date (click to choose)",
        width=350,
        height=40,
        min_date=trip_win[0] if trip_win else None,
        max_date=trip_win[1] if trip_win else None
    )

    visit_date.pack(pady=8)

    # =====================================================
    # COST
    # =====================================================

    cost_label = ctk.CTkLabel(
        tourist_window,
        text="Estimated Place Cost: ₹0.00",
        font=(theme.FONT, 18, "bold"),
        text_color=theme.PRIMARY_DARK
    )

    cost_label.pack(pady=15)

    # =====================================================
    # PLACE COSTS
    # =====================================================

    place_costs = {

        # -------------------------------------------------
        # KARNATAKA
        # -------------------------------------------------

        "Bengaluru Palace": 300,
        "Lalbagh Botanical Garden": 100,
        "Cubbon Park": 100,

        "Mysore Palace": 200,
        "Chamundi Hills": 100,
        "Brindavan Gardens": 150,

        "Mangaluru Beach": 100,
        "Panambur Beach": 100,
        "Sultan Battery": 100,

        # -------------------------------------------------
        # KERALA
        # -------------------------------------------------

        "Fort Kochi": 150,
        "Mattancherry Palace": 200,
        "Marine Drive Kochi": 100,

        "Sree Padmanabhaswamy Temple": 100,
        "Napier Museum": 200,
        "Kovalam Beach": 150,

        "Kozhikode Beach": 100,
        "Beypore": 150,
        "Kappad Beach": 150,

        # -------------------------------------------------
        # TAMIL NADU
        # -------------------------------------------------

        "Marina Beach": 100,
        "Kapaleeshwarar Temple": 100,
        "Fort St George": 200,

        "Isha Yoga Center": 300,
        "Marudamalai Temple": 100,
        "VOC Park": 100,

        "Meenakshi Amman Temple": 150,
        "Thirumalai Nayakkar Palace": 200,
        "Gandhi Memorial Museum": 100,

        # -------------------------------------------------
        # CALIFORNIA
        # -------------------------------------------------

        "Hollywood Walk of Fame": 500,
        "Golden Gate Bridge": 500,
        "San Diego Zoo": 1500,

        "Universal Studios Hollywood": 6000,
        "Disneyland California": 7000,
        "Griffith Observatory": 500,

        # -------------------------------------------------
        # TEXAS
        # -------------------------------------------------

        "Space Center Houston": 2500,
        "Dallas World Aquarium": 1800,
        "The Alamo": 500,

        "Houston Zoo": 1500,
        "Dallas Arboretum": 1000,
        "Austin Capitol": 300,

        # -------------------------------------------------
        # NEW YORK
        # -------------------------------------------------

        "Statue of Liberty": 1500,
        "Times Square": 500,
        "Central Park": 300,

        "Niagara Falls": 1200,
        "Buffalo Zoo": 1000,
        "Rochester Museum": 800,

        # -------------------------------------------------
        # ONTARIO
        # -------------------------------------------------

        "CN Tower": 2500,
        "Royal Ontario Museum": 1800,
        "Toronto Islands": 1000,

        "Parliament Hill": 500,
        "Rideau Canal": 500,
        "Canadian Museum of History": 1200,

        "Royal Botanical Gardens": 1000,
        "HMCS Haida": 800,
        "Art Gallery of Hamilton": 700,

        # -------------------------------------------------
        # QUEBEC
        # -------------------------------------------------

        "Old Montreal": 500,
        "Notre-Dame Basilica": 700,
        "Mount Royal": 300,

        "Quebec City Old Town": 600,
        "Montmorency Falls": 1200,
        "Citadelle of Quebec": 800,

        "Laval Nature Centre": 500,
        "Cosmodome": 1200,
        "Centropolis": 500,

        # -------------------------------------------------
        # NEW SOUTH WALES
        # -------------------------------------------------

        "Sydney Opera House": 2500,
        "Sydney Harbour Bridge": 1800,
        "Bondi Beach": 800,

        "Newcastle Beach": 700,
        "Fort Scratchley": 800,
        "Newcastle Museum": 700,

        "Wollongong Botanic Garden": 500,
        "Wollongong Beach": 600,
        "Sea Cliff Bridge": 700,

        # -------------------------------------------------
        # VICTORIA
        # -------------------------------------------------

        "Melbourne Cricket Ground": 1800,
        "Federation Square": 500,
        "Royal Botanic Gardens Melbourne": 600,

        "Geelong Waterfront": 500,
        "National Wool Museum": 800,
        "Eastern Beach": 500,

        "Ballarat Wildlife Park": 1200,
        "Sovereign Hill": 1800,
        "Ballarat Botanical Gardens": 500,

        # -------------------------------------------------
        # ENGLAND
        # -------------------------------------------------

        "Big Ben": 1000,
        "Tower of London": 2000,
        "London Eye": 2500,

        "Manchester Museum": 1000,
        "Old Trafford": 1800,
        "Science and Industry Museum": 700,

        "Liverpool Cathedral": 800,
        "Royal Albert Dock": 700,
        "The Beatles Story": 1500,

        # -------------------------------------------------
        # SCOTLAND
        # -------------------------------------------------

        "Edinburgh Castle": 2200,
        "Royal Mile": 600,
        "Arthur's Seat": 300,

        "Glasgow Cathedral": 700,
        "Kelvingrove Art Gallery": 500,
        "Glasgow Science Centre": 1000,

        "Aberdeen Maritime Museum": 600,
        "Duthie Park": 300,
        "Aberdeen Beach": 400,
        "Alcatraz Island": 3000,
        "Fisherman's Wharf": 400,
        "Balboa Park": 500,
        "USS Midway Museum": 1800,
        "Lady Bird Lake": 400,
        "Bullock Texas State History Museum": 900,
        "George Eastman Museum": 1200,
        "Highland Park": 300,
        "Albright-Knox Art Gallery": 1000,
        "Reunion Tower": 900,
        "Museum of Fine Arts Houston": 900
    }

    # =====================================================
    # DESTINATION BASED TOURIST PLACES
    # =====================================================

    destination_places = {

        # -------------------------------------------------
        # KARNATAKA
        # -------------------------------------------------

        "Bengaluru": [
            "Bengaluru Palace",
            "Lalbagh Botanical Garden",
            "Cubbon Park"
        ],

        "Mysuru": [
            "Mysore Palace",
            "Chamundi Hills",
            "Brindavan Gardens"
        ],

        "Mangaluru": [
            "Mangaluru Beach",
            "Panambur Beach",
            "Sultan Battery"
        ],

        # -------------------------------------------------
        # KERALA
        # -------------------------------------------------

        "Kochi": [
            "Fort Kochi",
            "Mattancherry Palace",
            "Marine Drive Kochi"
        ],

        "Thiruvananthapuram": [
            "Sree Padmanabhaswamy Temple",
            "Napier Museum",
            "Kovalam Beach"
        ],

        "Kozhikode": [
            "Kozhikode Beach",
            "Beypore",
            "Kappad Beach"
        ],

        # -------------------------------------------------
        # TAMIL NADU
        # -------------------------------------------------

        "Chennai": [
            "Marina Beach",
            "Kapaleeshwarar Temple",
            "Fort St George"
        ],

        "Coimbatore": [
            "Isha Yoga Center",
            "Marudamalai Temple",
            "VOC Park"
        ],

        "Madurai": [
            "Meenakshi Amman Temple",
            "Thirumalai Nayakkar Palace",
            "Gandhi Memorial Museum"
        ],

        # -------------------------------------------------
        # CALIFORNIA
        # -------------------------------------------------

        "Los Angeles": [
            "Hollywood Walk of Fame",
            "Universal Studios Hollywood",
            "Griffith Observatory"
        ],

        "San Francisco": [
            "Golden Gate Bridge",
            "Alcatraz Island",
            "Fisherman's Wharf"
        ],

        "San Diego": [
            "San Diego Zoo",
            "Balboa Park",
            "USS Midway Museum"
        ],

        # -------------------------------------------------
        # TEXAS
        # -------------------------------------------------

        "Houston": [
            "Space Center Houston",
            "Houston Zoo",
            "Museum of Fine Arts Houston"
        ],

        "Dallas": [
            "Dallas World Aquarium",
            "Dallas Arboretum",
            "Reunion Tower"
        ],

        "Austin": [
            "Austin Capitol",
            "Lady Bird Lake",
            "Bullock Texas State History Museum"
        ],

        # -------------------------------------------------
        # NEW YORK
        # -------------------------------------------------

        "New York City": [
            "Statue of Liberty",
            "Times Square",
            "Central Park"
        ],

        "Buffalo": [
            "Niagara Falls",
            "Buffalo Zoo",
            "Albright-Knox Art Gallery"
        ],

        "Rochester": [
            "Rochester Museum",
            "George Eastman Museum",
            "Highland Park"
        ],

        # -------------------------------------------------
        # ONTARIO
        # -------------------------------------------------

        "Toronto": [
            "CN Tower",
            "Royal Ontario Museum",
            "Toronto Islands"
        ],

        "Ottawa": [
            "Parliament Hill",
            "Rideau Canal",
            "Canadian Museum of History"
        ],

        "Hamilton": [
            "Royal Botanical Gardens",
            "HMCS Haida",
            "Art Gallery of Hamilton"
        ],

        # -------------------------------------------------
        # QUEBEC
        # -------------------------------------------------

        "Montreal": [
            "Old Montreal",
            "Notre-Dame Basilica",
            "Mount Royal"
        ],

        "Quebec City": [
            "Quebec City Old Town",
            "Montmorency Falls",
            "Citadelle of Quebec"
        ],

        "Laval": [
            "Laval Nature Centre",
            "Cosmodome",
            "Centropolis"
        ],

        # -------------------------------------------------
        # NEW SOUTH WALES
        # -------------------------------------------------

        "Sydney": [
            "Sydney Opera House",
            "Sydney Harbour Bridge",
            "Bondi Beach"
        ],

        "Newcastle": [
            "Newcastle Beach",
            "Fort Scratchley",
            "Newcastle Museum"
        ],

        "Wollongong": [
            "Wollongong Botanic Garden",
            "Wollongong Beach",
            "Sea Cliff Bridge"
        ],

        # -------------------------------------------------
        # VICTORIA
        # -------------------------------------------------

        "Melbourne": [
            "Melbourne Cricket Ground",
            "Federation Square",
            "Royal Botanic Gardens Melbourne"
        ],

        "Geelong": [
            "Geelong Waterfront",
            "National Wool Museum",
            "Eastern Beach"
        ],

        "Ballarat": [
            "Ballarat Wildlife Park",
            "Sovereign Hill",
            "Ballarat Botanical Gardens"
        ],

        # -------------------------------------------------
        # ENGLAND
        # -------------------------------------------------

        "London": [
            "Big Ben",
            "Tower of London",
            "London Eye"
        ],

        "Manchester": [
            "Manchester Museum",
            "Old Trafford",
            "Science and Industry Museum"
        ],

        "Liverpool": [
            "Liverpool Cathedral",
            "Royal Albert Dock",
            "The Beatles Story"
        ],

        # -------------------------------------------------
        # SCOTLAND
        # -------------------------------------------------

        "Edinburgh": [
            "Edinburgh Castle",
            "Royal Mile",
            "Arthur's Seat"
        ],

        "Glasgow": [
            "Glasgow Cathedral",
            "Kelvingrove Art Gallery",
            "Glasgow Science Centre"
        ],

        "Aberdeen": [
            "Aberdeen Maritime Museum",
            "Duthie Park",
            "Aberdeen Beach"
        ]
    }

    # =====================================================
    # FIND DESTINATION FROM BOOKING
    # =====================================================

    def load_destination():

        connection = None
        cursor = None

        try:

            connection = connect_database()
            cursor = connection.cursor()

            query = """
                SELECT
                    c.City_Name
                FROM booking b
                JOIN city c
                    ON b.Destination_City_ID = c.City_ID
                WHERE b.Booking_ID = %s
            """

            cursor.execute(
                query,
                (booking_id,)
            )

            result = cursor.fetchone()

            if not result:

                place_name.configure(
                    values=["No Destination Found"]
                )

                place_name.set(
                    "No Destination Found"
                )

                return

            destination_city = result[0]

            places = destination_places.get(
                destination_city,
                []
            )

            place_data.clear()

            if places:

                for place in places:

                    place_data[place] = place_costs.get(
                        place,
                        500
                    )

                place_name.configure(
                    values=places
                )

                place_name.set(
                    "Select Place"
                )

            else:

                place_name.configure(
                    values=["No Places Available"]
                )

                place_name.set(
                    "No Places Available"
                )

        except Exception as error:

            messagebox.showerror(
                "Database Error",
                f"Could not load tourist places.\n\n{error}",
                parent=tourist_window
            )

        finally:

            if cursor:
                cursor.close()

            if connection:
                connection.close()

    # =====================================================
    # CALCULATE PLACE COST
    # =====================================================

    def calculate_cost(choice=None):

        selected_place = place_name.get()

        if selected_place not in place_data:

            cost_label.configure(
                text="Estimated Place Cost: ₹0.00"
            )

            return

        base_cost = place_data[selected_place]

        # -------------------------------------------------
        # Guide charge
        # -------------------------------------------------

        if guide_required.get() == "Yes":

            guide_charge = 500

        else:

            guide_charge = 0

        total_cost = base_cost + guide_charge

        cost_label.configure(
            text=f"Estimated Place Cost: ₹{total_cost:,.2f}"
        )

    # =====================================================
    # GUIDE REQUIRED CHANGE
    # =====================================================

    def guide_required_changed(choice=None):

        if guide_required.get() == "Yes":

            guide_name.configure(
                values=guide_names
            )

            guide_name.set(
                "Select Guide"
            )

        elif guide_required.get() == "No":

            guide_name.configure(
                values=["Not Required"]
            )

            guide_name.set(
                "Not Required"
            )

        else:

            guide_name.configure(
                values=["Select Guide"]
            )

            guide_name.set(
                "Select Guide"
            )

        calculate_cost()

    guide_required.configure(
        command=guide_required_changed
    )

    place_name.configure(
        command=calculate_cost
    )

    # =====================================================
    # DATE VALIDATION
    # =====================================================

    def get_visit_date():

        date_value = visit_date.get().strip()

        if date_value == "":

            messagebox.showwarning(
                "Missing Information",
                "Please enter Visit Date.",
                parent=tourist_window
            )

            return None

        try:

            visit_date_obj = datetime.strptime(
                date_value,
                "%d-%m-%Y"
            )

            return visit_date_obj

        except ValueError:

            messagebox.showwarning(
                "Invalid Date",
                "Visit Date must be in DD-MM-YYYY format.\n\n"
                "Example: 25-08-2026",
                parent=tourist_window
            )

            return None

    # =====================================================
    # SAVE TOURIST PLACE
    # =====================================================

    def save_place():

        selected_place = place_name.get()
        guide_required_value = guide_required.get()
        selected_guide = guide_name.get()

        # -------------------------------------------------
        # PLACE
        # -------------------------------------------------

        if selected_place not in place_data:

            messagebox.showwarning(
                "Missing Information",
                "Please select a tourist place.",
                parent=tourist_window
            )

            return False

        # -------------------------------------------------
        # GUIDE REQUIRED
        # -------------------------------------------------

        if guide_required_value not in ["Yes", "No"]:

            messagebox.showwarning(
                "Missing Information",
                "Please select whether a guide is required.",
                parent=tourist_window
            )

            return False

        # -------------------------------------------------
        # GUIDE NAME
        # -------------------------------------------------

        if guide_required_value == "Yes":

            if selected_guide not in guide_names:

                messagebox.showwarning(
                    "Missing Information",
                    "Please select a guide.",
                    parent=tourist_window
                )

                return False

        else:

            selected_guide = None

        # -------------------------------------------------
        # VISIT DATE
        # -------------------------------------------------

        visit_date_obj = get_visit_date()

        if visit_date_obj is None:

            return False

        problem = trip_rules.check_inside_trip(
            booking_id,
            visit_date_obj,
            visit_date_obj
        )

        if problem:

            messagebox.showwarning(
                "Invalid Visit Date",
                "The visit date must be inside your trip.\n\n" + problem,
                parent=tourist_window
            )

            return False

        # -------------------------------------------------
        # COST
        # -------------------------------------------------

        base_cost = place_data[selected_place]

        if guide_required_value == "Yes":

            guide_charge = 500

        else:

            guide_charge = 0

        total_cost = base_cost + guide_charge

        # =================================================
        # IMPORTANT DATABASE CONVERSION
        #
        # Guide_Required is an INTEGER column.
        #
        # Yes -> 1
        # No  -> 0
        # =================================================

        guide_required_integer = (
            1
            if guide_required_value == "Yes"
            else 0
        )

        connection = None
        cursor = None

        try:

            connection = connect_database()
            cursor = connection.cursor()

            # -------------------------------------------------
            # CHECK EXISTING PLACE
            # -------------------------------------------------

            cursor.execute(
                """
                SELECT Place_ID
                FROM tourist_place
                WHERE Booking_ID = %s
                LIMIT 1
                """,
                (booking_id,)
            )

            existing = cursor.fetchone()

            # -------------------------------------------------
            # UPDATE EXISTING
            # -------------------------------------------------

            if existing:

                place_id = existing[0]

                query = """
                    UPDATE tourist_place
                    SET
                        Place_Name = %s,
                        Guide_Required = %s,
                        Guide_Name = %s,
                        Visit_Date = %s,
                        Place_Cost = %s
                    WHERE Place_ID = %s
                """

                values = (
                    selected_place,
                    guide_required_integer,
                    selected_guide,
                    visit_date_obj.strftime("%Y-%m-%d"),
                    total_cost,
                    place_id
                )

                cursor.execute(
                    query,
                    values
                )

                message = (
                    "Tourist place details "
                    "updated successfully!"
                )

            # -------------------------------------------------
            # INSERT NEW
            # -------------------------------------------------

            else:

                query = """
                    INSERT INTO tourist_place
                    (
                        Booking_ID,
                        Place_Name,
                        Guide_Required,
                        Guide_Name,
                        Visit_Date,
                        Place_Cost
                    )
                    VALUES
                    (
                        %s,
                        %s,
                        %s,
                        %s,
                        %s,
                        %s
                    )
                """

                values = (
                    booking_id,
                    selected_place,
                    guide_required_integer,
                    selected_guide,
                    visit_date_obj.strftime("%Y-%m-%d"),
                    total_cost
                )

                cursor.execute(
                    query,
                    values
                )

                message = (
                    "Tourist place details "
                    "saved successfully!"
                )

            connection.commit()

            messagebox.showinfo(
                "Success",
                message,
                parent=tourist_window
            )

            return True

        except Exception as error:

            if connection:

                connection.rollback()

            messagebox.showerror(
                "Database Error",
                f"Could not save tourist place details.\n\n"
                f"{error}",
                parent=tourist_window
            )

            return False

        finally:

            if cursor:
                cursor.close()

            if connection:
                connection.close()

    # =====================================================
    # LOAD EXISTING TOURIST PLACE
    # =====================================================

    def load_existing_place():

        connection = None
        cursor = None

        try:

            connection = connect_database()
            cursor = connection.cursor()

            query = """
                SELECT
                    Place_Name,
                    Guide_Required,
                    Guide_Name,
                    Visit_Date,
                    Place_Cost
                FROM tourist_place
                WHERE Booking_ID = %s
                ORDER BY Place_ID DESC
                LIMIT 1
            """

            cursor.execute(
                query,
                (booking_id,)
            )

            result = cursor.fetchone()

            if not result:

                return

            (
                saved_place,
                saved_guide_required,
                saved_guide_name,
                saved_visit_date,
                saved_place_cost
            ) = result

            # -------------------------------------------------
            # PLACE
            # -------------------------------------------------

            if saved_place in place_data:

                place_name.set(
                    saved_place
                )

            # -------------------------------------------------
            # GUIDE REQUIRED
            # -------------------------------------------------

            if saved_guide_required == 1:

                guide_required.set(
                    "Yes"
                )

                guide_name.configure(
                    values=guide_names
                )

                if saved_guide_name:

                    guide_name.set(
                        saved_guide_name
                    )

                else:

                    guide_name.set(
                        "Select Guide"
                    )

            else:

                guide_required.set(
                    "No"
                )

                guide_name.configure(
                    values=["Not Required"]
                )

                guide_name.set(
                    "Not Required"
                )

            # -------------------------------------------------
            # VISIT DATE
            # -------------------------------------------------

            if saved_visit_date:

                visit_date.delete(
                    0,
                    "end"
                )

                if hasattr(
                    saved_visit_date,
                    "strftime"
                ):

                    visit_date.insert(
                        0,
                        saved_visit_date.strftime(
                            "%d-%m-%Y"
                        )
                    )

            # -------------------------------------------------
            # COST
            # -------------------------------------------------

            calculate_cost()

        except Exception as error:

            messagebox.showerror(
                "Database Error",
                f"Could not load tourist place details.\n\n"
                f"{error}",
                parent=tourist_window
            )

        finally:

            if cursor:
                cursor.close()

            if connection:
                connection.close()

    # =====================================================
    # BUTTON FRAME
    # =====================================================

    button_frame = ctk.CTkFrame(
        tourist_window,
        fg_color="transparent"
    )

    button_frame.pack(pady=25)

    # =====================================================
    # SAVE BUTTON
    # =====================================================

    save_button = ctk.CTkButton(
        button_frame,
        text="SAVE",
        width=130,
        command=save_place
    )

    save_button.pack(
        side="left",
        padx=8
    )

    # =====================================================
    # SKIP BUTTON
    # =====================================================

    def skip_place():

        result = messagebox.askyesno(
            "Skip Tourist Place",
            "Do you want to skip Tourist Place details?\n\n"
            "Any place already saved for this booking "
            "will be removed.",
            parent=tourist_window
        )

        if not result:

            return

        if not trip_rules.clear_section(
            booking_id,
            "tourist_place",
            tourist_window
        ):

            return

        # -------------------------------------------------
        # GO TO PAYMENT PAGE
        # -------------------------------------------------

        payment_page(
            booking_id,
            tourist_window
        )

    skip_button = ctk.CTkButton(
        button_frame,
        text="SKIP",
        width=130,
        fg_color=theme.NEUTRAL,
        hover_color=theme.NEUTRAL_HOVER,
        command=skip_place
    )

    skip_button.pack(
        side="left",
        padx=8
    )

    # =====================================================
    # NEXT BUTTON
    # =====================================================

    def place_form_is_empty():

        return (
            place_name.get() not in place_data
            and guide_required.get() == "Select Yes / No"
            and visit_date.get() == ""
        )

    def next_page():

        if place_form_is_empty():

            messagebox.showwarning(
                "Nothing to save",
                "Please fill in the tourist place details and "
                "click SAVE.\n\n"
                "If you do not need a tourist place, click SKIP.",
                parent=tourist_window
            )

            return

        if save_place():

            payment_page(
                booking_id,
                tourist_window
            )

    next_button = ctk.CTkButton(
        button_frame,
        text="NEXT",
        width=130,
        command=next_page
    )

    next_button.pack(
        side="left",
        padx=8
    )

    # =====================================================
    # CLOSE WINDOW
    # =====================================================

    def close_window():

        tourist_window.destroy()
        parent.deiconify()

    tourist_window.protocol(
        "WM_DELETE_WINDOW",
        close_window
    )

    # =====================================================
    # LOAD DESTINATION PLACES
    # =====================================================

    load_destination()

    # =====================================================
    # LOAD EXISTING TOURIST PLACE
    # =====================================================

    load_existing_place()