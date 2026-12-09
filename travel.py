import customtkinter as ctk
import theme
import pricing
from date_picker import DatePicker
from tkinter import messagebox
from datetime import datetime

from database import connect_database
from stay import stay_page


# =========================================================
# TRAVEL DETAILS PAGE
# =========================================================

def travel_page(user_id, parent, existing_booking_id=None):

    parent.withdraw()

    travel_window = ctk.CTkToplevel(parent)

    travel_window.title("Travel Details")

    # =====================================================
    # FULL SCREEN / MAXIMIZED
    # =====================================================

    try:
        travel_window.state("zoomed")
    except:
        try:
            travel_window.attributes("-fullscreen", True)
        except:
            travel_window.geometry("1200x800")

    travel_window.resizable(True, True)

    # =====================================================
    # VARIABLES
    # =====================================================

    origin_country_data = {}
    origin_state_data = {}
    origin_city_data = {}

    destination_country_data = {}
    destination_state_data = {}
    destination_city_data = {}

    booking_id = existing_booking_id

    # =====================================================
    # FIXED DESTINATION BASE COSTS
    # =====================================================


    # =====================================================
    # TRANSPORT MULTIPLIERS
    # =====================================================


    # =====================================================
    # TITLE
    # =====================================================

    title = ctk.CTkLabel(
        travel_window,
        text="TRAVEL DETAILS",
        font=(theme.FONT, 30, "bold"),
        text_color=theme.PRIMARY_DARK
    )

    title.pack(pady=(15, 5))

    # =====================================================
    # MAIN AREA
    # =====================================================

    # This frame leaves space at the bottom for buttons.
    main_area = ctk.CTkFrame(
        travel_window,
        fg_color="transparent"
    )

    main_area.pack(
        fill="both",
        expand=True,
        padx=30,
        pady=(5, 0)
    )

    # =====================================================
    # SCROLLABLE CONTENT
    # =====================================================

    content_frame = ctk.CTkScrollableFrame(
        main_area,
        fg_color="transparent"
    )

    content_frame.pack(
        fill="both",
        expand=True,
        padx=20,
        pady=5
    )

    # =====================================================
    # ORIGIN
    # =====================================================

    origin_label = ctk.CTkLabel(
        content_frame,
        text="ORIGIN",
        font=(theme.FONT, 21, "bold"),
        text_color=theme.PRIMARY_DARK
    )

    origin_label.pack(pady=(5, 5))

    origin_country = ctk.CTkComboBox(
        content_frame,
        values=["Loading..."],
        width=380,
        height=40
    )

    origin_country.pack(pady=4)

    origin_state = ctk.CTkComboBox(
        content_frame,
        values=["Select Country First"],
        width=380,
        height=40
    )

    origin_state.pack(pady=4)

    origin_city = ctk.CTkComboBox(
        content_frame,
        values=["Select State First"],
        width=380,
        height=40
    )

    origin_city.pack(pady=4)

    # =====================================================
    # DESTINATION
    # =====================================================

    destination_label = ctk.CTkLabel(
        content_frame,
        text="DESTINATION",
        font=(theme.FONT, 21, "bold"),
        text_color=theme.PRIMARY_DARK
    )

    destination_label.pack(pady=(12, 5))

    destination_country = ctk.CTkComboBox(
        content_frame,
        values=["Loading..."],
        width=380,
        height=40
    )

    destination_country.pack(pady=4)

    destination_state = ctk.CTkComboBox(
        content_frame,
        values=["Select Country First"],
        width=380,
        height=40
    )

    destination_state.pack(pady=4)

    destination_city = ctk.CTkComboBox(
        content_frame,
        values=["Select State First"],
        width=380,
        height=40
    )

    destination_city.pack(pady=4)

    # =====================================================
    # TRAVEL DATE
    # =====================================================

    travel_date = DatePicker(
        content_frame,
        placeholder="Travel Date (click to choose)",
        width=380,
        height=40,
        min_date=lambda: datetime.now().date(),
        command=lambda: (return_date_check(), calculate_travel_cost())
    )

    travel_date.pack(pady=4)

    # =====================================================
    # RETURN DATE
    # =====================================================

    def travel_date_or_today():

        try:
            return datetime.strptime(
                travel_date.get(),
                "%d-%m-%Y"
            ).date()
        except ValueError:
            return datetime.now().date()

    def return_date_check():

        # a return date before the new travel date is cleared

        if return_date.get() == "":
            return

        try:

            chosen = datetime.strptime(
                return_date.get(),
                "%d-%m-%Y"
            ).date()

            if chosen < travel_date_or_today():
                return_date.set("")

        except ValueError:

            return_date.set("")

    return_date = DatePicker(
        content_frame,
        placeholder="Return Date - Optional (click to choose)",
        width=380,
        height=40,
        min_date=travel_date_or_today,
        command=lambda: calculate_travel_cost()
    )

    return_date.pack(pady=4)

    # =====================================================
    # TRANSPORT
    # =====================================================

    transport_mode = ctk.CTkComboBox(
        content_frame,
        values=[
            "Select Origin & Destination First"
        ],
        width=380,
        height=40
    )

    transport_mode.set("Select Transport")
    transport_mode.pack(pady=4)

    # =====================================================
    # NUMBER OF TRAVELLERS
    # =====================================================

    travelers = ctk.CTkComboBox(
        content_frame,
        values=[str(i) for i in range(1, 11)],
        width=380,
        height=40
    )

    travelers.set("1")
    travelers.pack(pady=4)

    # =====================================================
    # ESTIMATED TRAVEL COST
    # =====================================================

    cost_label = ctk.CTkLabel(
        content_frame,
        text="Estimated Travel Cost: ₹0.00",
        font=(theme.FONT, 20, "bold"),
        text_color=theme.PRIMARY_DARK
    )

    cost_label.pack(pady=(10, 3))

    cost_info_label = ctk.CTkLabel(
        content_frame,
        text="Select destination and transport to calculate the estimated cost.",
        font=(theme.FONT, 14)
    )

    cost_info_label.pack(pady=2)

    # =====================================================
    # STATUS
    # =====================================================

    status_label = ctk.CTkLabel(
        content_frame,
        text="",
        font=(theme.FONT, 14, "bold")
    )

    status_label.pack(pady=(3, 10))

    # =====================================================
    # CALCULATE TRAVEL COST
    # =====================================================

    def calculate_travel_cost(*args):

        origin = origin_city.get()
        destination = destination_city.get()
        transport = transport_mode.get()

        if (
            origin not in pricing.CITIES
            or destination not in pricing.CITIES
        ):

            cost_label.configure(
                text="Estimated Travel Cost: ₹0.00"
            )

            cost_info_label.configure(
                text=(
                    "Select origin, destination and transport "
                    "to calculate the estimated cost."
                )
            )

            return 0

        if transport not in pricing.ALL_MODES:

            cost_label.configure(
                text="Estimated Travel Cost: ₹0.00"
            )

            cost_info_label.configure(
                text="Now select a transport mode."
            )

            return 0

        try:
            number_of_travelers = int(
                travelers.get()
            )
        except ValueError:
            number_of_travelers = 1

        round_trip = (return_date.get() != "")

        total_cost = pricing.transport_cost(
            origin,
            destination,
            transport,
            number_of_travelers,
            round_trip
        )

        cost_label.configure(
            text=f"Estimated Travel Cost: ₹{total_cost:,.2f}"
        )

        trip_kind = "round trip" if round_trip else "one way"

        cost_info_label.configure(
            text=(
                f"{origin} → {destination} • {transport} • "
                f"{number_of_travelers} traveller(s) • {trip_kind}"
            )
        )

        return total_cost

    # =====================================================
    # ONLY SENSIBLE TRANSPORT FOR THE CHOSEN PLACES
    # =====================================================

    def update_transport_options(*args):

        origin = origin_city.get()
        destination = destination_city.get()

        if (
            origin in pricing.CITIES
            and destination in pricing.CITIES
        ):

            options = pricing.allowed_transport(
                origin,
                destination
            )

            if not options:
                options = ["Choose different cities"]

        else:

            options = ["Select Origin & Destination First"]

        transport_mode.configure(
            values=options
        )

        if transport_mode.get() not in options:
            transport_mode.set("Select Transport")

        calculate_travel_cost()

    # =====================================================
    # LOAD COUNTRIES
    # =====================================================

    def load_countries():

        connection = None
        cursor = None

        try:

            connection = connect_database()
            cursor = connection.cursor()

            query = """
                SELECT Country_ID, Country_Name
                FROM country
                ORDER BY Country_Name
            """

            cursor.execute(query)

            rows = cursor.fetchall()

            country_names = []

            for country_id, country_name in rows:

                country_names.append(
                    country_name
                )

                origin_country_data[
                    country_name
                ] = country_id

                destination_country_data[
                    country_name
                ] = country_id

            origin_country.configure(
                values=country_names
            )

            destination_country.configure(
                values=country_names
            )

            origin_country.set(
                "Select Country"
            )

            destination_country.set(
                "Select Country"
            )

        except Exception as error:

            messagebox.showerror(
                "Database Error",
                f"Could not load countries.\n\n{error}",
                parent=travel_window
            )

        finally:

            if cursor:
                cursor.close()

            if connection:
                connection.close()

    # =====================================================
    # ORIGIN STATES
    # =====================================================

    def load_origin_states(country_name):

        origin_state_data.clear()
        origin_city_data.clear()

        origin_state.configure(
            values=["Select State"]
        )

        origin_city.configure(
            values=["Select State First"]
        )

        origin_state.set(
            "Select State"
        )

        origin_city.set(
            "Select State First"
        )

        country_id = origin_country_data.get(
            country_name
        )

        if not country_id:
            return

        connection = None
        cursor = None

        try:

            connection = connect_database()
            cursor = connection.cursor()

            query = """
                SELECT State_ID, State_Name
                FROM state
                WHERE Country_ID = %s
                ORDER BY State_Name
            """

            cursor.execute(
                query,
                (country_id,)
            )

            rows = cursor.fetchall()

            state_names = []

            for state_id, state_name in rows:

                state_names.append(
                    state_name
                )

                origin_state_data[
                    state_name
                ] = state_id

            if state_names:

                origin_state.configure(
                    values=state_names
                )

                origin_state.set(
                    "Select State"
                )

            else:

                origin_state.configure(
                    values=["No States Found"]
                )

                origin_state.set(
                    "No States Found"
                )

        except Exception as error:

            messagebox.showerror(
                "Database Error",
                f"Could not load states.\n\n{error}",
                parent=travel_window
            )

        finally:

            if cursor:
                cursor.close()

            if connection:
                connection.close()

    # =====================================================
    # ORIGIN CITIES
    # =====================================================

    def load_origin_cities(state_name):

        origin_city_data.clear()

        origin_city.configure(
            values=["Select City"]
        )

        origin_city.set(
            "Select City"
        )

        state_id = origin_state_data.get(
            state_name
        )

        if not state_id:
            return

        connection = None
        cursor = None

        try:

            connection = connect_database()
            cursor = connection.cursor()

            query = """
                SELECT City_ID, City_Name
                FROM city
                WHERE State_ID = %s
                ORDER BY City_Name
            """

            cursor.execute(
                query,
                (state_id,)
            )

            rows = cursor.fetchall()

            city_names = []

            for city_id, city_name in rows:

                city_names.append(
                    city_name
                )

                origin_city_data[
                    city_name
                ] = city_id

            if city_names:

                origin_city.configure(
                    values=city_names
                )

                origin_city.set(
                    "Select City"
                )

            else:

                origin_city.configure(
                    values=["No Cities Found"]
                )

                origin_city.set(
                    "No Cities Found"
                )

        except Exception as error:

            messagebox.showerror(
                "Database Error",
                f"Could not load cities.\n\n{error}",
                parent=travel_window
            )

        finally:

            if cursor:
                cursor.close()

            if connection:
                connection.close()

    # =====================================================
    # DESTINATION STATES
    # =====================================================

    def load_destination_states(country_name):

        destination_state_data.clear()
        destination_city_data.clear()

        destination_state.configure(
            values=["Select State"]
        )

        destination_city.configure(
            values=["Select State First"]
        )

        destination_state.set(
            "Select State"
        )

        destination_city.set(
            "Select State First"
        )

        cost_label.configure(
            text="Estimated Travel Cost: ₹0.00"
        )

        cost_info_label.configure(
            text="Select destination city and transport."
        )

        country_id = destination_country_data.get(
            country_name
        )

        if not country_id:
            return

        connection = None
        cursor = None

        try:

            connection = connect_database()
            cursor = connection.cursor()

            query = """
                SELECT State_ID, State_Name
                FROM state
                WHERE Country_ID = %s
                ORDER BY State_Name
            """

            cursor.execute(
                query,
                (country_id,)
            )

            rows = cursor.fetchall()

            state_names = []

            for state_id, state_name in rows:

                state_names.append(
                    state_name
                )

                destination_state_data[
                    state_name
                ] = state_id

            if state_names:

                destination_state.configure(
                    values=state_names
                )

                destination_state.set(
                    "Select State"
                )

            else:

                destination_state.configure(
                    values=["No States Found"]
                )

                destination_state.set(
                    "No States Found"
                )

        except Exception as error:

            messagebox.showerror(
                "Database Error",
                f"Could not load states.\n\n{error}",
                parent=travel_window
            )

        finally:

            if cursor:
                cursor.close()

            if connection:
                connection.close()

    # =====================================================
    # DESTINATION CITIES
    # =====================================================

    def load_destination_cities(state_name):

        destination_city_data.clear()

        destination_city.configure(
            values=["Select City"]
        )

        destination_city.set(
            "Select City"
        )

        cost_label.configure(
            text="Estimated Travel Cost: ₹0.00"
        )

        cost_info_label.configure(
            text="Select destination city and transport."
        )

        state_id = destination_state_data.get(
            state_name
        )

        if not state_id:
            return

        connection = None
        cursor = None

        try:

            connection = connect_database()
            cursor = connection.cursor()

            query = """
                SELECT City_ID, City_Name
                FROM city
                WHERE State_ID = %s
                ORDER BY City_Name
            """

            cursor.execute(
                query,
                (state_id,)
            )

            rows = cursor.fetchall()

            city_names = []

            for city_id, city_name in rows:

                city_names.append(
                    city_name
                )

                destination_city_data[
                    city_name
                ] = city_id

            if city_names:

                destination_city.configure(
                    values=city_names
                )

                destination_city.set(
                    "Select City"
                )

            else:

                destination_city.configure(
                    values=["No Cities Found"]
                )

                destination_city.set(
                    "No Cities Found"
                )

        except Exception as error:

            messagebox.showerror(
                "Database Error",
                f"Could not load cities.\n\n{error}",
                parent=travel_window
            )

        finally:

            if cursor:
                cursor.close()

            if connection:
                connection.close()

    # =====================================================
    # DROPDOWN COMMANDS
    # =====================================================

    def origin_country_changed(choice):
        load_origin_states(choice)
        update_transport_options()

    def origin_state_changed(choice):
        load_origin_cities(choice)
        update_transport_options()

    def destination_country_changed(choice):
        load_destination_states(choice)
        update_transport_options()

    def destination_state_changed(choice):
        load_destination_cities(choice)
        update_transport_options()

    origin_country.configure(
        command=origin_country_changed
    )

    origin_state.configure(
        command=origin_state_changed
    )

    origin_city.configure(
        command=lambda choice: update_transport_options()
    )

    destination_country.configure(
        command=destination_country_changed
    )

    destination_state.configure(
        command=destination_state_changed
    )

    destination_city.configure(
        command=lambda choice: update_transport_options()
    )

    transport_mode.configure(
        command=lambda choice: calculate_travel_cost()
    )

    travelers.configure(
        command=lambda choice: calculate_travel_cost()
    )

    # =====================================================
    # SAVE / UPDATE TRAVEL
    # =====================================================

    def save_booking():

        nonlocal booking_id

        origin_city_name = origin_city.get()
        destination_city_name = destination_city.get()

        travel_date_value = (
            travel_date.get().strip()
        )

        return_date_value = (
            return_date.get().strip()
        )

        transport = transport_mode.get()

        number_of_travelers = travelers.get()

        # -------------------------------------------------
        # ORIGIN
        # -------------------------------------------------

        if origin_city_name not in origin_city_data:

            messagebox.showwarning(
                "Missing Information",
                "Please select the origin city.",
                parent=travel_window
            )

            return

        # -------------------------------------------------
        # DESTINATION
        # -------------------------------------------------

        if destination_city_name not in destination_city_data:

            messagebox.showwarning(
                "Missing Information",
                "Please select the destination city.",
                parent=travel_window
            )

            return

        if (
            origin_city_data[origin_city_name]
            == destination_city_data[destination_city_name]
        ):

            messagebox.showwarning(
                "Invalid Cities",
                "Origin and destination cannot be the same city.",
                parent=travel_window
            )

            return

        # -------------------------------------------------
        # TRAVEL DATE
        # -------------------------------------------------

        if travel_date_value == "":

            messagebox.showwarning(
                "Missing Information",
                "Please enter the travel date.",
                parent=travel_window
            )

            return

        # -------------------------------------------------
        # TRAVEL DATE CONVERSION
        # -------------------------------------------------

        try:

            travel_date_obj = datetime.strptime(
                travel_date_value,
                "%d-%m-%Y"
            )

            travel_date_mysql = (
                travel_date_obj.strftime(
                    "%Y-%m-%d"
                )
            )

        except ValueError:

            messagebox.showwarning(
                "Invalid Date",
                "Please enter Travel Date in DD-MM-YYYY format.\n\n"
                "Example: 25-08-2026",
                parent=travel_window
            )

            return

        if travel_date_obj.date() < datetime.now().date():

            messagebox.showwarning(
                "Invalid Date",
                "Travel Date cannot be in the past.",
                parent=travel_window
            )

            return

        # -------------------------------------------------
        # RETURN DATE
        # -------------------------------------------------

        return_date_mysql = None

        if return_date_value != "":

            try:

                return_date_obj = datetime.strptime(
                    return_date_value,
                    "%d-%m-%Y"
                )

                if return_date_obj < travel_date_obj:

                    messagebox.showwarning(
                        "Invalid Date",
                        "Return date cannot be before travel date.",
                        parent=travel_window
                    )

                    return

                return_date_mysql = (
                    return_date_obj.strftime(
                        "%Y-%m-%d"
                    )
                )

            except ValueError:

                messagebox.showwarning(
                    "Invalid Date",
                    "Please enter Return Date in DD-MM-YYYY format.\n\n"
                    "Example: 30-08-2026",
                    parent=travel_window
                )

                return

        # -------------------------------------------------
        # TRANSPORT
        # -------------------------------------------------

        if transport not in pricing.ALL_MODES:

            messagebox.showwarning(
                "Missing Information",
                "Please select the transport mode.",
                parent=travel_window
            )

            return

        if transport not in pricing.allowed_transport(
            origin_city_name,
            destination_city_name
        ):

            messagebox.showwarning(
                "Invalid Transport",
                f"{transport} is not available from "
                f"{origin_city_name} to {destination_city_name}.\n\n"
                "Please choose one of the transport modes "
                "shown in the list.",
                parent=travel_window
            )

            return

        # -------------------------------------------------
        # TRAVELLERS
        # -------------------------------------------------

        try:

            number_of_travelers_int = int(
                number_of_travelers
            )

            if number_of_travelers_int <= 0:
                raise ValueError

        except ValueError:

            messagebox.showwarning(
                "Invalid Travelers",
                "Please select a valid number of travelers.",
                parent=travel_window
            )

            return

        # -------------------------------------------------
        # CITY IDS
        # -------------------------------------------------

        origin_city_id = origin_city_data[
            origin_city_name
        ]

        destination_city_id = destination_city_data[
            destination_city_name
        ]

        # -------------------------------------------------
        # AUTOMATIC PRICE
        # -------------------------------------------------

        estimated_cost = calculate_travel_cost()

        # =================================================
        # DATABASE
        # =================================================

        connection = None
        cursor = None

        try:

            connection = connect_database()
            cursor = connection.cursor()

            # =================================================
            # UPDATE EXISTING BOOKING
            # =================================================

            if booking_id is not None:

                query = """
                    UPDATE booking
                    SET
                        Origin_City_ID = %s,
                        Destination_City_ID = %s,
                        Travel_Date = %s,
                        Return_Date = %s,
                        Transport_Mode = %s,
                        No_of_Travellers = %s
                    WHERE Booking_ID = %s
                    AND User_ID = %s
                """

                values = (
                    origin_city_id,
                    destination_city_id,
                    travel_date_mysql,
                    return_date_mysql,
                    transport,
                    number_of_travelers_int,
                    booking_id,
                    user_id
                )

                cursor.execute(
                    query,
                    values
                )

                message = (
                    "Travel details updated successfully!"
                )

            # =================================================
            # INSERT NEW BOOKING
            # =================================================

            else:

                query = """
                    INSERT INTO booking
                    (
                        User_ID,
                        Origin_City_ID,
                        Destination_City_ID,
                        Travel_Date,
                        Return_Date,
                        Transport_Mode,
                        No_of_Travellers
                    )
                    VALUES
                    (
                        %s,
                        %s,
                        %s,
                        %s,
                        %s,
                        %s,
                        %s
                    )
                """

                values = (
                    user_id,
                    origin_city_id,
                    destination_city_id,
                    travel_date_mysql,
                    return_date_mysql,
                    transport,
                    number_of_travelers_int
                )

                cursor.execute(
                    query,
                    values
                )

                booking_id = cursor.lastrowid

                message = (
                    "Travel details saved successfully!"
                )

            connection.commit()

            status_label.configure(
                text="Travel details saved successfully."
            )

            messagebox.showinfo(
                "Success",
                (
                    f"{message}\n\n"
                    f"Estimated Travel Cost: "
                    f"₹{estimated_cost:,.2f}"
                ),
                parent=travel_window
            )

        except Exception as error:

            if connection:
                connection.rollback()

            messagebox.showerror(
                "Database Error",
                (
                    "Could not save travel details.\n\n"
                    f"{error}"
                ),
                parent=travel_window
            )

        finally:

            if cursor:
                cursor.close()

            if connection:
                connection.close()

    # =====================================================
    # LOAD EXISTING BOOKING
    # =====================================================

    def load_existing_booking():

        nonlocal booking_id

        connection = None
        cursor = None

        try:

            connection = connect_database()
            cursor = connection.cursor()

            # -------------------------------------------------
            # FIND LATEST BOOKING
            # -------------------------------------------------

            if booking_id is None:

                query = """
                    SELECT Booking_ID, Booking_Status
                    FROM booking
                    WHERE User_ID = %s
                    ORDER BY Booking_ID DESC
                    LIMIT 1
                """

                cursor.execute(
                    query,
                    (user_id,)
                )

                result = cursor.fetchone()

                # A cancelled / rejected booking is finished.
                # The user starts a brand new booking instead.

                if result and result[1] != "Cancelled":
                    booking_id = result[0]

            # -------------------------------------------------
            # NO BOOKING
            # -------------------------------------------------

            if booking_id is None:

                status_label.configure(
                    text="New travel booking"
                )

                return

            # -------------------------------------------------
            # GET BOOKING
            # -------------------------------------------------

            query = """
                SELECT
                    Origin_City_ID,
                    Destination_City_ID,
                    Travel_Date,
                    Return_Date,
                    Transport_Mode,
                    No_of_Travellers
                FROM booking
                WHERE Booking_ID = %s
                AND User_ID = %s
            """

            cursor.execute(
                query,
                (
                    booking_id,
                    user_id
                )
            )

            result = cursor.fetchone()

            if not result:

                booking_id = None

                status_label.configure(
                    text="New travel booking"
                )

                return

            (
                origin_city_id,
                destination_city_id,
                saved_travel_date,
                saved_return_date,
                saved_transport,
                saved_travelers
            ) = result

            # =================================================
            # ORIGIN CITY
            # =================================================

            cursor.execute(
                """
                SELECT
                    c.City_Name,
                    s.State_ID,
                    s.State_Name,
                    co.Country_ID,
                    co.Country_Name
                FROM city c
                JOIN state s
                    ON c.State_ID = s.State_ID
                JOIN country co
                    ON s.Country_ID = co.Country_ID
                WHERE c.City_ID = %s
                """,
                (origin_city_id,)
            )

            origin_result = cursor.fetchone()

            # =================================================
            # DESTINATION CITY
            # =================================================

            cursor.execute(
                """
                SELECT
                    c.City_Name,
                    s.State_ID,
                    s.State_Name,
                    co.Country_ID,
                    co.Country_Name
                FROM city c
                JOIN state s
                    ON c.State_ID = s.State_ID
                JOIN country co
                    ON s.Country_ID = co.Country_ID
                WHERE c.City_ID = %s
                """,
                (destination_city_id,)
            )

            destination_result = cursor.fetchone()

            # =================================================
            # LOAD ORIGIN
            # =================================================

            if origin_result:

                (
                    city_name,
                    state_id,
                    state_name,
                    country_id,
                    country_name
                ) = origin_result

                origin_country.set(
                    country_name
                )

                cursor.execute(
                    """
                    SELECT State_ID, State_Name
                    FROM state
                    WHERE Country_ID = %s
                    ORDER BY State_Name
                    """,
                    (country_id,)
                )

                states = cursor.fetchall()

                origin_state_data.clear()

                state_names = []

                for sid, sname in states:

                    state_names.append(
                        sname
                    )

                    origin_state_data[
                        sname
                    ] = sid

                origin_state.configure(
                    values=state_names
                )

                origin_state.set(
                    state_name
                )

                cursor.execute(
                    """
                    SELECT City_ID, City_Name
                    FROM city
                    WHERE State_ID = %s
                    ORDER BY City_Name
                    """,
                    (state_id,)
                )

                cities = cursor.fetchall()

                origin_city_data.clear()

                city_names = []

                for cid, cname in cities:

                    city_names.append(
                        cname
                    )

                    origin_city_data[
                        cname
                    ] = cid

                origin_city.configure(
                    values=city_names
                )

                origin_city.set(
                    city_name
                )

            # =================================================
            # LOAD DESTINATION
            # =================================================

            if destination_result:

                (
                    city_name,
                    state_id,
                    state_name,
                    country_id,
                    country_name
                ) = destination_result

                destination_country.set(
                    country_name
                )

                cursor.execute(
                    """
                    SELECT State_ID, State_Name
                    FROM state
                    WHERE Country_ID = %s
                    ORDER BY State_Name
                    """,
                    (country_id,)
                )

                states = cursor.fetchall()

                destination_state_data.clear()

                state_names = []

                for sid, sname in states:

                    state_names.append(
                        sname
                    )

                    destination_state_data[
                        sname
                    ] = sid

                destination_state.configure(
                    values=state_names
                )

                destination_state.set(
                    state_name
                )

                cursor.execute(
                    """
                    SELECT City_ID, City_Name
                    FROM city
                    WHERE State_ID = %s
                    ORDER BY City_Name
                    """,
                    (state_id,)
                )

                cities = cursor.fetchall()

                destination_city_data.clear()

                city_names = []

                for cid, cname in cities:

                    city_names.append(
                        cname
                    )

                    destination_city_data[
                        cname
                    ] = cid

                destination_city.configure(
                    values=city_names
                )

                destination_city.set(
                    city_name
                )

            # =================================================
            # TRAVEL DATE
            # =================================================

            if saved_travel_date:

                if hasattr(
                    saved_travel_date,
                    "strftime"
                ):

                    travel_date.delete(
                        0,
                        "end"
                    )

                    travel_date.insert(
                        0,
                        saved_travel_date.strftime(
                            "%d-%m-%Y"
                        )
                    )

            # =================================================
            # RETURN DATE
            # =================================================

            if saved_return_date:

                if hasattr(
                    saved_return_date,
                    "strftime"
                ):

                    return_date.delete(
                        0,
                        "end"
                    )

                    return_date.insert(
                        0,
                        saved_return_date.strftime(
                            "%d-%m-%Y"
                        )
                    )

            # =================================================
            # TRANSPORT
            # =================================================

            if saved_transport:

                transport_mode.set(
                    saved_transport
                )

            # =================================================
            # TRAVELLERS
            # =================================================

            if saved_travelers:

                travelers.set(
                    str(saved_travelers)
                )

            # =================================================
            # RECALCULATE PRICE
            # =================================================

            update_transport_options()

            status_label.configure(
                text=(
                    "Previous travel details loaded. "
                    "You can continue."
                )
            )

        except Exception as error:

            messagebox.showerror(
                "Database Error",
                (
                    "Could not load previous "
                    f"travel details.\n\n{error}"
                ),
                parent=travel_window
            )

        finally:

            if cursor:
                cursor.close()

            if connection:
                connection.close()

    # =====================================================
    # FIXED BOTTOM BUTTON BAR
    # =====================================================

    # IMPORTANT:
    # This is OUTSIDE content_frame.
    # Therefore it cannot disappear below the form.

    button_bar = ctk.CTkFrame(
        travel_window,
        height=75,
        fg_color=("#FFFFFF", "#1E293B")
    )

    button_bar.pack(
        fill="x",
        side="bottom",
        padx=0,
        pady=0
    )

    button_bar.pack_propagate(False)

    # =====================================================
    # BUTTON INNER FRAME
    # =====================================================

    button_frame = ctk.CTkFrame(
        button_bar,
        fg_color="transparent"
    )

    button_frame.pack(
        expand=True
    )

    # =====================================================
    # SAVE / UPDATE BUTTON
    # =====================================================

    save_button = ctk.CTkButton(
        button_frame,
        text="SAVE / UPDATE",
        width=180,
        height=45,
        font=(theme.FONT, 15, "bold"),
        command=save_booking
    )

    save_button.pack(
        side="left",
        padx=10
    )

    # =====================================================
    # NEXT BUTTON
    # =====================================================

    next_button = ctk.CTkButton(
        button_frame,
        text="NEXT",
        width=180,
        height=45,
        font=(theme.FONT, 15, "bold")
    )

    next_button.pack(
        side="left",
        padx=10
    )

    # =====================================================
    # NEXT -> STAY
    # =====================================================

    def go_next():

        if booking_id is None:

            messagebox.showwarning(
                "Warning",
                "Please save the travel details first.",
                parent=travel_window
            )

            return

        stay_page(
            booking_id,
            travel_window
        )

    next_button.configure(
        command=go_next
    )

    # =====================================================
    # CLOSE WINDOW
    # =====================================================

    def close_window():

        travel_window.destroy()

        parent.deiconify()

    travel_window.protocol(
        "WM_DELETE_WINDOW",
        close_window
    )

    # =====================================================
    # LOAD COUNTRIES
    # =====================================================

    load_countries()

    # =====================================================
    # LOAD PREVIOUS BOOKING
    # =====================================================

    load_existing_booking()