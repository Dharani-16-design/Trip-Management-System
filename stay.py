import customtkinter as ctk
import theme
from tkinter import messagebox
from datetime import datetime

from database import connect_database
import trip_rules
import pricing
from date_picker import DatePicker
from food import food_page


# =========================================================
# STAY PAGE
# =========================================================

def stay_page(booking_id, parent):

    parent.withdraw()

    stay_window = ctk.CTkToplevel(parent)

    stay_window.title("Stay Details")

    # Open maximized
    stay_window.state("zoomed")

    # Allow resizing
    stay_window.resizable(True, True)

    # =====================================================
    # TRIP FACTS (dates allowed in the calendar, price level)
    # =====================================================

    trip_info = trip_rules.get_trip_info(booking_id)
    trip_win = trip_rules.trip_window(booking_id)

    first_day = trip_win[0] if trip_win else None
    last_day = trip_win[1] if trip_win else None

    stay_level_value = (
        pricing.stay_level(trip_info["destination"])
        if trip_info else 1.0
    )

    # =====================================================
    # TITLE
    # =====================================================

    title = ctk.CTkLabel(
        stay_window,
        text="STAY DETAILS",
        font=(theme.FONT, 28, "bold"),
        text_color=theme.PRIMARY_DARK
    )

    title.pack(pady=20)

    # =====================================================
    # STAY TYPE
    # =====================================================

    stay_type = ctk.CTkComboBox(
        stay_window,
        values=[
            "Hotel",
            "Resort",
            "Hostel",
            "Guest House",
            "Homestay"
        ],
        width=350
    )

    stay_type.set("Select Stay Type")
    stay_type.pack(pady=8)

    # =====================================================
    # STAY NAME
    # =====================================================

    stay_name = ctk.CTkComboBox(
        stay_window,
        values=["Select Stay Type First"],
        width=350
    )

    stay_name.set("Select Stay Type First")
    stay_name.pack(pady=8)

    # =====================================================
    # CHECK IN
    # =====================================================

    def check_out_start():

        try:
            return datetime.strptime(
                check_in.get(),
                "%d-%m-%Y"
            )
        except ValueError:
            return first_day

    def check_in_changed():

        # a check-out before the new check-in is cleared

        if check_out.get() != "":

            try:

                if (
                    datetime.strptime(check_out.get(), "%d-%m-%Y")
                    <= datetime.strptime(check_in.get(), "%d-%m-%Y")
                ):
                    check_out.set("")

            except ValueError:

                check_out.set("")

        calculate_cost()

    check_in = DatePicker(
        stay_window,
        placeholder="Check-In Date (click to choose)",
        width=350,
        height=40,
        min_date=first_day,
        max_date=last_day,
        command=check_in_changed
    )

    check_in.pack(pady=8)

    # =====================================================
    # CHECK OUT
    # =====================================================

    check_out = DatePicker(
        stay_window,
        placeholder="Check-Out Date (click to choose)",
        width=350,
        height=40,
        min_date=check_out_start,
        max_date=last_day,
        command=lambda: calculate_cost()
    )

    check_out.pack(pady=8)

    # =====================================================
    # NUMBER OF ROOMS
    # =====================================================

    rooms = ctk.CTkComboBox(
        stay_window,
        values=[str(i) for i in range(1, 11)],
        width=350
    )

    rooms.set("1")
    rooms.pack(pady=8)

    # =====================================================
    # COST
    # =====================================================

    cost_label = ctk.CTkLabel(
        stay_window,
        text="Estimated Stay Cost: ₹0.00",
        font=(theme.FONT, 18, "bold"),
        text_color=theme.PRIMARY_DARK
    )

    cost_label.pack(pady=12)

    # =====================================================
    # INFORMATION
    # =====================================================

    info_label = ctk.CTkLabel(
        stay_window,
        text="Stay is optional. You can skip this section.",
        font=(theme.FONT, 14)
    )

    info_label.pack(pady=5)

    # =====================================================
    # STAY PRICES
    # =====================================================

    stay_prices = {
        "Hotel": 2500,
        "Resort": 4500,
        "Hostel": 1000,
        "Guest House": 1800,
        "Homestay": 1500
    }

    # =====================================================
    # STAY NAMES
    # =====================================================

    stay_names = {

        "Hotel": [
            "Grand Hotel",
            "City View Hotel",
            "Royal Hotel"
        ],

        "Resort": [
            "Paradise Resort",
            "Green Valley Resort",
            "Beach Resort"
        ],

        "Hostel": [
            "City Hostel",
            "Backpacker Hostel",
            "Central Hostel"
        ],

        "Guest House": [
            "Comfort Guest House",
            "Family Guest House",
            "Central Guest House"
        ],

        "Homestay": [
            "Cozy Homestay",
            "Family Homestay",
            "Traditional Homestay"
        ]
    }

    # =====================================================
    # UPDATE STAY NAMES
    # =====================================================

    def load_stay_names(choice):

        names = stay_names.get(
            choice,
            []
        )

        if names:

            stay_name.configure(
                values=names
            )

            stay_name.set(
                names[0]
            )

        else:

            stay_name.configure(
                values=["Select Stay Type First"]
            )

            stay_name.set(
                "Select Stay Type First"
            )

        calculate_cost()

    stay_type.configure(
        command=load_stay_names
    )

    # =====================================================
    # CALCULATE COST
    # =====================================================

    def calculate_cost(*args):

        selected_type = stay_type.get()

        if selected_type not in stay_prices:

            cost_label.configure(
                text="Estimated Stay Cost: ₹0.00"
            )

            return 0

        try:

            room_count = int(
                rooms.get()
            )

        except ValueError:

            room_count = 1

        check_in_value = check_in.get().strip()
        check_out_value = check_out.get().strip()

        nights = 1

        if check_in_value != "" and check_out_value != "":

            try:

                check_in_obj = datetime.strptime(
                    check_in_value,
                    "%d-%m-%Y"
                )

                check_out_obj = datetime.strptime(
                    check_out_value,
                    "%d-%m-%Y"
                )

                difference = (
                    check_out_obj - check_in_obj
                ).days

                if difference > 0:
                    nights = difference

            except ValueError:

                nights = 1

        price_per_night = pricing.level_price(
            stay_prices[selected_type],
            stay_level_value
        )

        total_cost = (
            price_per_night
            * room_count
            * nights
        )

        cost_label.configure(
            text=f"Estimated Stay Cost: ₹{total_cost:,.2f}"
        )

        return total_cost

    # =====================================================
    # UPDATE COST WHEN ROOMS CHANGE
    # =====================================================

    rooms.configure(
        command=lambda choice: calculate_cost()
    )

    # =====================================================
    # DATE VALIDATION
    # =====================================================

    def get_dates():

        check_in_value = check_in.get().strip()
        check_out_value = check_out.get().strip()

        # -------------------------------------------------
        # CHECK-IN
        # -------------------------------------------------

        if check_in_value == "":

            messagebox.showwarning(
                "Missing Information",
                "Please enter Check-In date.",
                parent=stay_window
            )

            return None

        # -------------------------------------------------
        # CHECK-OUT
        # -------------------------------------------------

        if check_out_value == "":

            messagebox.showwarning(
                "Missing Information",
                "Please enter Check-Out date.",
                parent=stay_window
            )

            return None

        # -------------------------------------------------
        # CONVERT CHECK-IN
        # -------------------------------------------------

        try:

            check_in_obj = datetime.strptime(
                check_in_value,
                "%d-%m-%Y"
            )

        except ValueError:

            messagebox.showwarning(
                "Invalid Date",
                "Check-In date must be DD-MM-YYYY.\n\n"
                "Example: 25-08-2026",
                parent=stay_window
            )

            return None

        # -------------------------------------------------
        # CONVERT CHECK-OUT
        # -------------------------------------------------

        try:

            check_out_obj = datetime.strptime(
                check_out_value,
                "%d-%m-%Y"
            )

        except ValueError:

            messagebox.showwarning(
                "Invalid Date",
                "Check-Out date must be DD-MM-YYYY.\n\n"
                "Example: 30-08-2026",
                parent=stay_window
            )

            return None

        # -------------------------------------------------
        # CHECK DATE ORDER
        # -------------------------------------------------

        if check_out_obj <= check_in_obj:

            messagebox.showwarning(
                "Invalid Date",
                "Check-Out date must be after Check-In date.",
                parent=stay_window
            )

            return None

        return (
            check_in_obj,
            check_out_obj
        )

    # =====================================================
    # SAVE STAY
    # =====================================================

    def save_stay():

        selected_type = stay_type.get()
        selected_name = stay_name.get()

        # -------------------------------------------------
        # CHECK STAY TYPE
        # -------------------------------------------------

        if selected_type == "Select Stay Type":

            messagebox.showwarning(
                "Missing Information",
                "Please select a stay type.",
                parent=stay_window
            )

            return False

        # -------------------------------------------------
        # CHECK STAY NAME
        # -------------------------------------------------

        if selected_name not in stay_names.get(
            selected_type,
            []
        ):

            messagebox.showwarning(
                "Missing Information",
                "Please select a stay name.",
                parent=stay_window
            )

            return False

        # -------------------------------------------------
        # CHECK DATES
        # -------------------------------------------------

        dates = get_dates()

        if dates is None:
            return False

        check_in_obj, check_out_obj = dates

        problem = trip_rules.check_inside_trip(
            booking_id,
            check_in_obj,
            check_out_obj
        )

        if problem:

            messagebox.showwarning(
                "Invalid Stay Dates",
                "Stay dates must be inside your trip.\n\n" + problem,
                parent=stay_window
            )

            return False

        # -------------------------------------------------
        # ROOMS
        # -------------------------------------------------

        try:

            room_count = int(
                rooms.get()
            )

            if room_count <= 0:
                raise ValueError

        except ValueError:

            messagebox.showwarning(
                "Invalid Rooms",
                "Please select a valid number of rooms.",
                parent=stay_window
            )

            return False

        # -------------------------------------------------
        # COST
        # -------------------------------------------------

        nights = (
            check_out_obj - check_in_obj
        ).days

        price_per_night = pricing.level_price(
            stay_prices[selected_type],
            stay_level_value
        )

        total_cost = (
            price_per_night
            * room_count
            * nights
        )

        connection = None
        cursor = None

        try:

            connection = connect_database()
            cursor = connection.cursor()

            # -------------------------------------------------
            # CHECK EXISTING STAY
            # -------------------------------------------------

            cursor.execute(
                """
                SELECT Stay_ID
                FROM stay
                WHERE Booking_ID = %s
                LIMIT 1
                """,
                (booking_id,)
            )

            existing_stay = cursor.fetchone()

            # -------------------------------------------------
            # UPDATE EXISTING STAY
            # -------------------------------------------------

            if existing_stay:

                stay_id = existing_stay[0]

                query = """
                    UPDATE stay
                    SET
                        Stay_Type = %s,
                        Stay_Name = %s,
                        Check_In = %s,
                        Check_Out = %s,
                        No_of_Rooms = %s,
                        Stay_Cost = %s
                    WHERE Stay_ID = %s
                """

                values = (
                    selected_type,
                    selected_name,
                    check_in_obj.strftime("%Y-%m-%d"),
                    check_out_obj.strftime("%Y-%m-%d"),
                    room_count,
                    total_cost,
                    stay_id
                )

                cursor.execute(
                    query,
                    values
                )

                message = "Stay details updated successfully!"

            # -------------------------------------------------
            # INSERT NEW STAY
            # -------------------------------------------------

            else:

                query = """
                    INSERT INTO stay
                    (
                        Booking_ID,
                        Stay_Type,
                        Stay_Name,
                        Check_In,
                        Check_Out,
                        No_of_Rooms,
                        Stay_Cost
                    )
                    VALUES (%s, %s, %s, %s, %s, %s, %s)
                """

                values = (
                    booking_id,
                    selected_type,
                    selected_name,
                    check_in_obj.strftime("%Y-%m-%d"),
                    check_out_obj.strftime("%Y-%m-%d"),
                    room_count,
                    total_cost
                )

                cursor.execute(
                    query,
                    values
                )

                message = "Stay details saved successfully!"

            connection.commit()

            messagebox.showinfo(
                "Success",
                message,
                parent=stay_window
            )

            return True

        except Exception as error:

            if connection:
                connection.rollback()

            messagebox.showerror(
                "Database Error",
                f"Could not save stay details.\n\n{error}",
                parent=stay_window
            )

            return False

        finally:

            if cursor:
                cursor.close()

            if connection:
                connection.close()

    # =====================================================
    # LOAD EXISTING STAY
    # =====================================================

    def load_existing_stay():

        connection = None
        cursor = None

        try:

            connection = connect_database()
            cursor = connection.cursor()

            query = """
                SELECT
                    Stay_Type,
                    Stay_Name,
                    Check_In,
                    Check_Out,
                    No_of_Rooms,
                    Stay_Cost
                FROM stay
                WHERE Booking_ID = %s
                ORDER BY Stay_ID DESC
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
                saved_type,
                saved_name,
                saved_check_in,
                saved_check_out,
                saved_rooms,
                saved_cost
            ) = result

            # -------------------------------------------------
            # TYPE
            # -------------------------------------------------

            if saved_type in stay_names:

                stay_type.set(
                    saved_type
                )

                stay_name.configure(
                    values=stay_names[saved_type]
                )

            # -------------------------------------------------
            # NAME
            # -------------------------------------------------

            if saved_name:

                stay_name.set(
                    saved_name
                )

            # -------------------------------------------------
            # CHECK-IN
            # -------------------------------------------------

            if saved_check_in:

                check_in.delete(
                    0,
                    "end"
                )

                check_in.insert(
                    0,
                    saved_check_in.strftime(
                        "%d-%m-%Y"
                    )
                )

            # -------------------------------------------------
            # CHECK-OUT
            # -------------------------------------------------

            if saved_check_out:

                check_out.delete(
                    0,
                    "end"
                )

                check_out.insert(
                    0,
                    saved_check_out.strftime(
                        "%d-%m-%Y"
                    )
                )

            # -------------------------------------------------
            # ROOMS
            # -------------------------------------------------

            if saved_rooms:

                rooms.set(
                    str(saved_rooms)
                )

            # -------------------------------------------------
            # COST
            # -------------------------------------------------

            calculate_cost()

        except Exception as error:

            messagebox.showerror(
                "Database Error",
                f"Could not load stay details.\n\n{error}",
                parent=stay_window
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
        stay_window,
        fg_color="transparent"
    )

    button_frame.pack(pady=20)

    # =====================================================
    # SAVE BUTTON
    # =====================================================

    save_button = ctk.CTkButton(
        button_frame,
        text="SAVE",
        width=130,
        command=save_stay
    )

    save_button.pack(
        side="left",
        padx=5
    )

    # =====================================================
    # SKIP BUTTON
    # =====================================================

    def skip_stay():

        result = messagebox.askyesno(
            "Skip Stay",
            "Do you want to skip Stay details?\n\n"
            "Any stay already saved for this booking "
            "will be removed.",
            parent=stay_window
        )

        if not result:
            return

        if not trip_rules.clear_section(
            booking_id,
            "stay",
            stay_window
        ):
            return

        # -------------------------------------------------
        # GO TO FOOD PAGE
        # -------------------------------------------------

        food_page(
            booking_id,
            stay_window
        )

    skip_button = ctk.CTkButton(
        button_frame,
        text="SKIP",
        width=130,
        fg_color=theme.NEUTRAL,
        hover_color=theme.NEUTRAL_HOVER,
        command=skip_stay
    )

    skip_button.pack(
        side="left",
        padx=5
    )

    # =====================================================
    # NEXT BUTTON
    # =====================================================

    def stay_form_is_empty():

        return (
            stay_type.get() == "Select Stay Type"
            and check_in.get() == ""
            and check_out.get() == ""
        )

    def next_page():

        if stay_form_is_empty():

            messagebox.showwarning(
                "Nothing to save",
                "Please fill in the stay details and click SAVE.\n\n"
                "If you do not need a stay, click SKIP.",
                parent=stay_window
            )

            return

        # Save Stay first
        if save_stay():

            # -------------------------------------------------
            # GO TO FOOD PAGE
            # -------------------------------------------------

            food_page(
                booking_id,
                stay_window
            )

    next_button = ctk.CTkButton(
        button_frame,
        text="NEXT",
        width=130,
        command=next_page
    )

    next_button.pack(
        side="left",
        padx=5
    )

    # =====================================================
    # CLOSE
    # =====================================================

    def close_window():

        stay_window.destroy()
        parent.deiconify()

    stay_window.protocol(
        "WM_DELETE_WINDOW",
        close_window
    )

    # =====================================================
    # LOAD EXISTING STAY
    # =====================================================

    load_existing_stay()