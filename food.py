
import customtkinter as ctk
import theme
from tkinter import messagebox

from database import connect_database
import trip_rules
import pricing
from tourist_place import tourist_place_page


# =========================================================
# FOOD DETAILS PAGE
# =========================================================

def food_page(booking_id, parent):

    parent.withdraw()

    food_window = ctk.CTkToplevel(parent)

    food_window.title("Food Details")

    # Open maximized
    food_window.state("zoomed")

    # Allow resizing
    food_window.resizable(True, True)

    # =====================================================
    # TITLE
    # =====================================================

    title = ctk.CTkLabel(
        food_window,
        text="FOOD DETAILS",
        font=(theme.FONT, 28, "bold"),
        text_color=theme.PRIMARY_DARK
    )
    title.pack(pady=25)

    info = ctk.CTkLabel(
        food_window,
        text="Food details are optional",
        font=(theme.FONT, 16)
    )
    info.pack(pady=5)

    # =====================================================
    # TRIP FACTS (country price level, where food can be delivered)
    # =====================================================

    trip_info = trip_rules.get_trip_info(booking_id)

    food_level_value = (
        pricing.food_level(trip_info["destination"])
        if trip_info else 1.0
    )

    # price of one meal in India (INR)

    meal_prices = {
        "Vegetarian Meal": {
            "Breakfast": 120,
            "Lunch": 180,
            "Dinner": 200,
            "Snacks": 80
        },
        "Non-Vegetarian Meal": {
            "Breakfast": 160,
            "Lunch": 240,
            "Dinner": 280,
            "Snacks": 110
        }
    }

    # delivery places that make sense for THIS trip

    location_values = []

    if trip_info and trip_info["has_stay"]:
        location_values.append("Hotel")

    location_values.append("Restaurant")

    if trip_info:

        if trip_info["mode"] == "Aeroplane":
            location_values.append("Airport")

        elif trip_info["mode"] == "Train":
            location_values.append("Railway Station")

        elif trip_info["mode"] == "Bus":
            location_values.append("Bus Station")

    location_values.append("Tourist Place")

    # =====================================================
    # FOOD TYPE (VEG / NON-VEG)
    # =====================================================

    ctk.CTkLabel(
        food_window,
        text="FOOD TYPE",
        font=(theme.FONT, 18, "bold"),
        text_color=theme.PRIMARY_DARK
    ).pack(pady=(15, 4))

    food_category = ctk.CTkComboBox(
        food_window,
        values=list(meal_prices.keys()),
        width=350
    )
    food_category.set("Select Food Type")
    food_category.pack(pady=6)

    # =====================================================
    # SELECT FOOD (MEAL)
    # =====================================================

    ctk.CTkLabel(
        food_window,
        text="SELECT FOOD",
        font=(theme.FONT, 18, "bold"),
        text_color=theme.PRIMARY_DARK
    ).pack(pady=(12, 4))

    food_type = ctk.CTkComboBox(
        food_window,
        values=["Breakfast", "Lunch", "Dinner", "Snacks"],
        width=350
    )
    food_type.set("Select Food")
    food_type.pack(pady=6)

    # =====================================================
    # DELIVERY LOCATION
    # =====================================================

    ctk.CTkLabel(
        food_window,
        text="DELIVERY LOCATION",
        font=(theme.FONT, 18, "bold"),
        text_color=theme.PRIMARY_DARK
    ).pack(pady=(12, 4))

    delivery_location = ctk.CTkComboBox(
        food_window,
        values=location_values,
        width=350
    )
    delivery_location.set("Select Location")
    delivery_location.pack(pady=6)

    # =====================================================
    # QUANTITY
    # =====================================================

    ctk.CTkLabel(
        food_window,
        text="QUANTITY",
        font=(theme.FONT, 18, "bold"),
        text_color=theme.PRIMARY_DARK
    ).pack(pady=(12, 4))

    quantity = ctk.CTkComboBox(
        food_window,
        values=[str(i) for i in range(1, 11)],
        width=350
    )
    quantity.set("1")
    quantity.pack(pady=6)

    # =====================================================
    # COST
    # =====================================================

    cost_label = ctk.CTkLabel(
        food_window,
        text="Food Cost: ₹0.00",
        font=(theme.FONT, 18, "bold"),
        text_color=theme.PRIMARY_DARK
    )
    cost_label.pack(pady=12)

    def meal_price():
        """Price of one meal for the current choice (None if incomplete)."""

        category = food_category.get()
        meal = food_type.get()

        if category not in meal_prices:
            return None

        if meal not in meal_prices[category]:
            return None

        return pricing.level_price(
            meal_prices[category][meal],
            food_level_value
        )

    def calculate_cost(choice=None):

        price = meal_price()

        if price is None:
            cost_label.configure(text="Food Cost: ₹0.00")
            return

        try:
            count = int(quantity.get())
        except ValueError:
            count = 1

        cost_label.configure(
            text=f"Food Cost: ₹{price * count:,.2f}"
        )

    food_category.configure(command=calculate_cost)
    food_type.configure(command=calculate_cost)
    quantity.configure(command=calculate_cost)

    # =====================================================
    # LOAD EXISTING FOOD
    # =====================================================

    def load_existing_food():

        connection = None
        cursor = None

        try:
            connection = connect_database()
            cursor = connection.cursor()

            cursor.execute(
                """
                SELECT Food_Type,
                       Delivery_Location,
                       Quantity,
                       Food_Cost
                FROM food
                WHERE Booking_ID=%s
                ORDER BY Food_ID DESC
                LIMIT 1
                """,
                (booking_id,)
            )

            row = cursor.fetchone()

            if row:

                saved_food = str(row[0])

                if " - " in saved_food:

                    category, meal = saved_food.split(" - ", 1)

                    food_category.set(category)
                    food_type.set(meal)

                elif saved_food in meal_prices:

                    # old rows that only stored the veg / non-veg meal
                    food_category.set(saved_food)

                else:

                    # old rows that only stored Breakfast / Lunch ...
                    food_type.set(saved_food)

                if row[1] not in location_values:

                    location_values.append(row[1])

                    delivery_location.configure(
                        values=location_values
                    )

                delivery_location.set(row[1])
                quantity.set(str(row[2]))
                calculate_cost()

        except:
            pass

        finally:

            if cursor:
                cursor.close()

            if connection:
                connection.close()

    # =====================================================
    # SAVE FOOD
    # =====================================================

    def save_food():

        if food_category.get() not in meal_prices:

            messagebox.showwarning(
                "Warning",
                "Select the food type (vegetarian or non-vegetarian).",
                parent=food_window
            )
            return False

        if meal_price() is None:

            messagebox.showwarning(
                "Warning",
                "Select the food (Breakfast, Lunch, Dinner or Snacks).",
                parent=food_window
            )
            return False

        if delivery_location.get() not in location_values:

            messagebox.showwarning(
                "Warning",
                "Select delivery location.",
                parent=food_window
            )
            return False

        qty = int(quantity.get())

        total = meal_price() * qty

        saved_food_type = (
            f"{food_category.get()} - {food_type.get()}"
        )

        connection = None
        cursor = None

        try:

            connection = connect_database()
            cursor = connection.cursor()

            cursor.execute(
                """
                SELECT Food_ID
                FROM food
                WHERE Booking_ID=%s
                LIMIT 1
                """,
                (booking_id,)
            )

            existing = cursor.fetchone()

            if existing:

                cursor.execute(
                    """
                    UPDATE food
                    SET Food_Type=%s,
                        Delivery_Location=%s,
                        Quantity=%s,
                        Food_Cost=%s
                    WHERE Booking_ID=%s
                    """,
                    (
                        saved_food_type,
                        delivery_location.get(),
                        qty,
                        total,
                        booking_id
                    )
                )

            else:

                cursor.execute(
                    """
                    INSERT INTO food
                    (
                        Booking_ID,
                        Food_Type,
                        Delivery_Location,
                        Quantity,
                        Food_Cost
                    )
                    VALUES(%s,%s,%s,%s,%s)
                    """,
                    (
                        booking_id,
                        saved_food_type,
                        delivery_location.get(),
                        qty,
                        total
                    )
                )

            connection.commit()

            messagebox.showinfo(
                "Success",
                "Food details saved successfully!",
                parent=food_window
            )

            return True

        except Exception as error:

            if connection:
                connection.rollback()

            messagebox.showerror(
                "Database Error",
                str(error),
                parent=food_window
            )

            return False

        finally:

            if cursor:
                cursor.close()

            if connection:
                connection.close()

    # =====================================================
    # BUTTONS
    # =====================================================

    frame = ctk.CTkFrame(
        food_window,
        fg_color="transparent"
    )
    frame.pack(pady=25)

    ctk.CTkButton(
        frame,
        text="SAVE",
        width=140,
        command=save_food
    ).pack(side="left", padx=8)

    def skip_food():

        result = messagebox.askyesno(
            "Skip Food",
            "Do you want to skip Food details?\n\n"
            "Any food already saved for this booking "
            "will be removed.",
            parent=food_window
        )

        if not result:
            return

        if not trip_rules.clear_section(
            booking_id,
            "food",
            food_window
        ):
            return

        tourist_place_page(
            booking_id,
            food_window
        )

    ctk.CTkButton(
        frame,
        text="SKIP",
        width=140,
        fg_color=theme.NEUTRAL,
        hover_color=theme.NEUTRAL_HOVER,
        command=skip_food
    ).pack(side="left", padx=8)

    def food_form_is_empty():

        return (
            food_category.get() not in meal_prices
            and food_type.get() == "Select Food"
            and delivery_location.get() == "Select Location"
        )

    def next_page():

        if food_form_is_empty():

            messagebox.showwarning(
                "Nothing to save",
                "Please fill in the food details and click SAVE.\n\n"
                "If you do not need food, click SKIP.",
                parent=food_window
            )

            return

        if save_food():

            tourist_place_page(
                booking_id,
                food_window
            )

    ctk.CTkButton(
        frame,
        text="NEXT",
        width=140,
        command=next_page
    ).pack(side="left", padx=8)

    # =====================================================
    # CLOSE
    # =====================================================

    def close_window():

        food_window.destroy()
        parent.deiconify()

    food_window.protocol(
        "WM_DELETE_WINDOW",
        close_window
    )

    load_existing_food()