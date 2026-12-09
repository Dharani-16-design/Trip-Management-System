import customtkinter as ctk
import theme
from tkinter import messagebox
import os

import pricing
from database import connect_database
from payment_confirmation import payment_confirmation_page


# =========================================================
# PAYMENT PAGE
# =========================================================

def payment_page(booking_id, parent):

    parent.withdraw()

    payment_window = ctk.CTkToplevel(parent)

    payment_window.title("Payment")

    # =====================================================
    # FULL SCREEN / MAXIMIZED
    # =====================================================

    try:
        payment_window.state("zoomed")
    except:
        try:
            payment_window.attributes("-fullscreen", True)
        except:
            payment_window.geometry("1200x800")

    payment_window.resizable(True, True)

    # =====================================================
    # COST VARIABLES
    # =====================================================

    transportation_cost = 0.00
    stay_cost = 0.00
    food_cost = 0.00
    place_cost = 0.00
    total_amount = 0.00

    # =====================================================
    # SCROLLABLE MAIN FRAME
    # =====================================================

    main_frame = ctk.CTkScrollableFrame(
        payment_window,
        fg_color="transparent"
    )

    main_frame.pack(
        fill="both",
        expand=True,
        padx=20,
        pady=10
    )

    # =====================================================
    # TITLE
    # =====================================================

    title = ctk.CTkLabel(
        main_frame,
        text="PAYMENT",
        font=(theme.FONT, 30, "bold"),
        text_color=theme.PRIMARY_DARK
    )

    title.pack(pady=(15, 8))

    # =====================================================
    # INFORMATION
    # =====================================================

    info_label = ctk.CTkLabel(
        main_frame,
        text="Review your trip costs and complete payment.",
        font=(theme.FONT, 15)
    )

    info_label.pack(pady=5)

    # =====================================================
    # COST FRAME
    # =====================================================

    cost_frame = ctk.CTkFrame(
        main_frame,
        width=550
    )

    cost_frame.pack(
        pady=15,
        padx=20
    )

    # -----------------------------------------------------
    # TRANSPORTATION
    # -----------------------------------------------------

    transportation_label = ctk.CTkLabel(
        cost_frame,
        text="Transportation Cost: ₹0.00",
        font=(theme.FONT, 17)
    )

    transportation_label.pack(pady=6)

    # -----------------------------------------------------
    # STAY
    # -----------------------------------------------------

    stay_label = ctk.CTkLabel(
        cost_frame,
        text="Stay Cost: ₹0.00",
        font=(theme.FONT, 17)
    )

    stay_label.pack(pady=6)

    # -----------------------------------------------------
    # FOOD
    # -----------------------------------------------------

    food_label = ctk.CTkLabel(
        cost_frame,
        text="Food Cost: ₹0.00",
        font=(theme.FONT, 17)
    )

    food_label.pack(pady=6)

    # -----------------------------------------------------
    # TOURIST PLACE
    # -----------------------------------------------------

    place_label = ctk.CTkLabel(
        cost_frame,
        text="Place Cost: ₹0.00",
        font=(theme.FONT, 17)
    )

    place_label.pack(pady=6)

    # -----------------------------------------------------
    # TOTAL
    # -----------------------------------------------------

    total_label = ctk.CTkLabel(
        cost_frame,
        text="TOTAL AMOUNT: ₹0.00",
        font=(theme.FONT, 21, "bold"),
        text_color=theme.PRIMARY_DARK
    )

    total_label.pack(pady=12)

    # =====================================================
    # PAYMENT MODE
    # =====================================================

    payment_mode_label = ctk.CTkLabel(
        main_frame,
        text="PAYMENT MODE",
        font=(theme.FONT, 18, "bold"),
        text_color=theme.PRIMARY_DARK
    )

    payment_mode_label.pack(
        pady=(15, 5)
    )

    payment_mode = ctk.CTkComboBox(
        main_frame,
        values=[
            "UPI",
            "Debit Card",
            "Credit Card"
        ],
        width=350,
        height=40
    )

    payment_mode.set("Select Payment Mode")

    payment_mode.pack(
        pady=8
    )

    # =====================================================
    # PAYMENT AREA
    # =====================================================

    payment_area = ctk.CTkFrame(
        main_frame,
        fg_color="transparent"
    )

    payment_area.pack(
        pady=10
    )

    # =====================================================
    # QR LABEL
    # =====================================================

    qr_label = ctk.CTkLabel(
        payment_area,
        text=""
    )

    # IMPORTANT:
    # Do NOT pack QR label initially.
    # It will only appear for UPI.

    # =====================================================
    # UPI INFORMATION
    # =====================================================

    upi_info_label = ctk.CTkLabel(
        payment_area,
        text="",
        font=(theme.FONT, 14)
    )

    # Do not pack initially.

    # =====================================================
    # CARD PIN LABEL
    # =====================================================

    pin_label = ctk.CTkLabel(
        payment_area,
        text="",
        font=(theme.FONT, 15, "bold")
    )

    # Do not pack initially.

    # =====================================================
    # CARD PIN ENTRY
    # =====================================================

    pin_entry = ctk.CTkEntry(
        payment_area,
        width=200,
        height=40,
        show="*",
        placeholder_text="Enter 4-digit PIN"
    )

    # only digits, never more than 4

    def limit_pin(event=None):

        text = pin_entry.get()

        cleaned = "".join(
            ch for ch in text if ch.isdigit()
        )[:4]

        if cleaned != text:

            pin_entry.delete(0, "end")
            pin_entry.insert(0, cleaned)

    pin_entry.bind("<KeyRelease>", limit_pin)

    # Do not pack initially.

    # =====================================================
    # STATUS
    # =====================================================

    status_label = ctk.CTkLabel(
        main_frame,
        text="Payment Status: Pending",
        font=(theme.FONT, 16, "bold")
    )

    status_label.pack(
        pady=10
    )

    # =====================================================
    # QR IMAGE
    # =====================================================

    qr_image = None

    try:

        qr_path = os.path.join(
            os.path.dirname(__file__),
            "images",
            "upi_qr.png"
        )

        if os.path.exists(qr_path):

            from PIL import Image

            qr_pil = Image.open(
                qr_path
            )

            qr_pil = qr_pil.resize(
                (220, 220)
            )

            qr_image = ctk.CTkImage(
                light_image=qr_pil,
                dark_image=qr_pil,
                size=(220, 220)
            )

    except Exception:
        qr_image = None

    # =====================================================
    # HIDE ALL PAYMENT CONTROLS
    # =====================================================

    def hide_payment_controls():

        # Hide QR
        qr_label.pack_forget()

        # Remove QR image
        qr_label.configure(
            image=None,
            text=""
        )

        # Hide UPI information
        upi_info_label.pack_forget()

        upi_info_label.configure(
            text=""
        )

        # Hide PIN label
        pin_label.pack_forget()

        pin_label.configure(
            text=""
        )

        # Hide PIN entry
        pin_entry.pack_forget()

        # Clear PIN
        pin_entry.delete(
            0,
            "end"
        )

    # =====================================================
    # PAYMENT MODE CHANGE
    # =====================================================

    def payment_mode_changed(choice=None):

        # -------------------------------------------------
        # FIRST HIDE EVERYTHING
        # -------------------------------------------------

        hide_payment_controls()

        selected_mode = payment_mode.get()

        # =================================================
        # UPI
        # =================================================

        if selected_mode == "UPI":

            # -----------------------------
            # SHOW QR
            # -----------------------------

            qr_label.pack(
                pady=5
            )

            if qr_image:

                qr_label.configure(
                    image=qr_image,
                    text=""
                )

            else:

                qr_label.configure(
                    image=None,
                    text=(
                        "QR CODE IMAGE NOT FOUND\n\n"
                        "Make sure the file is:\n"
                        "images/upi_qr.png"
                    ),
                    font=(theme.FONT, 14)
                )

            # -----------------------------
            # SHOW UPI MESSAGE
            # -----------------------------

            upi_info_label.configure(
                text=(
                    "Scan the QR code to complete "
                    "the UPI payment."
                )
            )

            upi_info_label.pack(
                pady=5
            )

        # =================================================
        # DEBIT CARD
        # =================================================

        elif selected_mode == "Debit Card":

            pin_label.configure(
                text="Enter 4-digit demo PIN:"
            )

            pin_label.pack(
                pady=(10, 5)
            )

            pin_entry.pack(
                pady=5
            )

        # =================================================
        # CREDIT CARD
        # =================================================

        elif selected_mode == "Credit Card":

            pin_label.configure(
                text="Enter 4-digit demo PIN:"
            )

            pin_label.pack(
                pady=(10, 5)
            )

            pin_entry.pack(
                pady=5
            )

    payment_mode.configure(
        command=payment_mode_changed
    )

    # =====================================================
    # LOAD COSTS FROM PREVIOUS MODULES
    # =====================================================

    def load_costs():

        nonlocal transportation_cost
        nonlocal stay_cost
        nonlocal food_cost
        nonlocal place_cost
        nonlocal total_amount

        connection = None
        cursor = None

        try:

            connection = connect_database()
            cursor = connection.cursor()

            # =================================================
            # TRANSPORTATION COST
            # =================================================

            cursor.execute(
                """
                SELECT
                    b.Transport_Mode,
                    b.No_of_Travellers,
                    c.City_Name,
                    oc.City_Name,
                    b.Return_Date
                FROM booking b
                INNER JOIN city c
                    ON b.Destination_City_ID = c.City_ID
                INNER JOIN city oc
                    ON b.Origin_City_ID = oc.City_ID
                WHERE b.Booking_ID = %s
                """,
                (booking_id,)
            )

            travel_result = cursor.fetchone()

            if travel_result:

                transport_mode = travel_result[0]
                number_of_travelers = travel_result[1]

                transportation_cost = pricing.transport_cost(
                    travel_result[3],
                    travel_result[2],
                    transport_mode,
                    number_of_travelers,
                    travel_result[4] is not None
                )

            else:

                transportation_cost = 0.00

            # =================================================
            # STAY COST
            # =================================================

            cursor.execute(
                """
                SELECT
                    COALESCE(SUM(Stay_Cost), 0)
                FROM stay
                WHERE Booking_ID = %s
                """,
                (booking_id,)
            )

            result = cursor.fetchone()

            if result:

                stay_cost = float(
                    result[0] or 0
                )

            # =================================================
            # FOOD COST
            # =================================================

            cursor.execute(
                """
                SELECT
                    COALESCE(SUM(Food_Cost), 0)
                FROM food
                WHERE Booking_ID = %s
                """,
                (booking_id,)
            )

            result = cursor.fetchone()

            if result:

                food_cost = float(
                    result[0] or 0
                )

            # =================================================
            # TOURIST PLACE COST
            # =================================================

            cursor.execute(
                """
                SELECT
                    COALESCE(SUM(Place_Cost), 0)
                FROM tourist_place
                WHERE Booking_ID = %s
                """,
                (booking_id,)
            )

            result = cursor.fetchone()

            if result:

                place_cost = float(
                    result[0] or 0
                )

            # =================================================
            # TOTAL
            # =================================================

            total_amount = (
                transportation_cost
                + stay_cost
                + food_cost
                + place_cost
            )

            # =================================================
            # DISPLAY COSTS
            # =================================================

            transportation_label.configure(
                text=(
                    f"Transportation Cost: "
                    f"₹{transportation_cost:,.2f}"
                )
            )

            stay_label.configure(
                text=(
                    f"Stay Cost: "
                    f"₹{stay_cost:,.2f}"
                )
            )

            food_label.configure(
                text=(
                    f"Food Cost: "
                    f"₹{food_cost:,.2f}"
                )
            )

            place_label.configure(
                text=(
                    f"Place Cost: "
                    f"₹{place_cost:,.2f}"
                )
            )

            total_label.configure(
                text=(
                    f"TOTAL AMOUNT: "
                    f"₹{total_amount:,.2f}"
                )
            )

        except Exception as error:

            messagebox.showerror(
                "Database Error",
                (
                    "Could not load payment costs.\n\n"
                    f"{error}"
                ),
                parent=payment_window
            )

        finally:

            if cursor:
                cursor.close()

            if connection:
                connection.close()

    # =====================================================
    # LOAD EXISTING PAYMENT
    # =====================================================

    def load_existing_payment():

        connection = None
        cursor = None

        try:

            connection = connect_database()
            cursor = connection.cursor()

            cursor.execute(
                """
                SELECT
                    Payment_Mode,
                    Payment_Status
                FROM payment
                WHERE Booking_ID = %s
                ORDER BY Payment_ID DESC
                LIMIT 1
                """,
                (booking_id,)
            )

            result = cursor.fetchone()

            if result:

                saved_mode = result[0]
                saved_status = result[1]

                if saved_mode:

                    payment_mode.set(
                        saved_mode
                    )

                    payment_mode_changed(
                        saved_mode
                    )

                if saved_status:

                    status_label.configure(
                        text=(
                            f"Payment Status: "
                            f"{saved_status}"
                        )
                    )

        except Exception as error:

            messagebox.showerror(
                "Database Error",
                (
                    "Could not load payment details.\n\n"
                    f"{error}"
                ),
                parent=payment_window
            )

        finally:

            if cursor:
                cursor.close()

            if connection:
                connection.close()

    # =====================================================
    # VALIDATE DEMO PIN
    # =====================================================

    def validate_demo_pin():

        pin = pin_entry.get().strip()

        # -------------------------------------------------
        # EXACTLY 4 DIGITS
        # -------------------------------------------------

        if len(pin) != 4:

            messagebox.showwarning(
                "Invalid PIN",
                "Please enter exactly 4 digits.",
                parent=payment_window
            )

            return False

        if not pin.isdigit():

            messagebox.showwarning(
                "Invalid PIN",
                "PIN must contain only numbers.",
                parent=payment_window
            )

            return False

        return True

    # =====================================================
    # SAVE PAYMENT
    # =====================================================

    def save_payment():

        selected_mode = payment_mode.get()

        # -------------------------------------------------
        # PAYMENT MODE
        # -------------------------------------------------

        if selected_mode not in [
            "UPI",
            "Debit Card",
            "Credit Card"
        ]:

            messagebox.showwarning(
                "Missing Information",
                "Please select a payment mode.",
                parent=payment_window
            )

            return False

        # -------------------------------------------------
        # CARD PIN
        # -------------------------------------------------

        if selected_mode in [
            "Debit Card",
            "Credit Card"
        ]:

            if not validate_demo_pin():

                return False

        # -------------------------------------------------
        # UPI CONFIRMATION
        # -------------------------------------------------

        if selected_mode == "UPI":

            result = messagebox.askyesno(
                "Confirm UPI Payment",
                (
                    "Have you completed the payment "
                    "using the QR code?"
                ),
                parent=payment_window
            )

            if not result:

                return False

        # =================================================
        # DATABASE
        # =================================================

        connection = None
        cursor = None

        try:

            connection = connect_database()
            cursor = connection.cursor()

            # =================================================
            # CHECK EXISTING PAYMENT
            # =================================================

            cursor.execute(
                """
                SELECT Payment_ID, Payment_Status
                FROM payment
                WHERE Booking_ID = %s
                ORDER BY Payment_ID DESC
                LIMIT 1
                """,
                (booking_id,)
            )

            existing = cursor.fetchone()

            # =================================================
            # ALREADY PAID - NEVER CHARGE / CHANGE TWICE
            # =================================================

            if existing and existing[1] == "Paid":

                messagebox.showinfo(
                    "Already Paid",
                    "Payment for this booking is already completed.",
                    parent=payment_window
                )

                return False

            # =================================================
            # UPDATE EXISTING PAYMENT
            # =================================================

            if existing:

                payment_id = existing[0]

                cursor.execute(
                    """
                    UPDATE payment
                    SET
                        Transportation_Cost = %s,
                        Stay_Cost = %s,
                        Food_Cost = %s,
                        Place_Cost = %s,
                        Total_Amount = %s,
                        Payment_Mode = %s,
                        Payment_Status = %s
                    WHERE Payment_ID = %s
                    """,
                    (
                        transportation_cost,
                        stay_cost,
                        food_cost,
                        place_cost,
                        total_amount,
                        selected_mode,
                        "Paid",
                        payment_id
                    )
                )

            # =================================================
            # INSERT NEW PAYMENT
            # =================================================

            else:

                cursor.execute(
                    """
                    INSERT INTO payment
                    (
                        Booking_ID,
                        Transportation_Cost,
                        Stay_Cost,
                        Food_Cost,
                        Place_Cost,
                        Total_Amount,
                        Payment_Mode,
                        Payment_Status
                    )
                    VALUES
                    (
                        %s,
                        %s,
                        %s,
                        %s,
                        %s,
                        %s,
                        %s,
                        %s
                    )
                    """,
                    (
                        booking_id,
                        transportation_cost,
                        stay_cost,
                        food_cost,
                        place_cost,
                        total_amount,
                        selected_mode,
                        "Paid"
                    )
                )

            # =================================================
            # COMMIT
            # =================================================

            connection.commit()

            # =================================================
            # UPDATE STATUS
            # =================================================

            status_label.configure(
                text="Payment Status: Paid"
            )

            messagebox.showinfo(
                "Payment Successful",
                (
                    "Payment completed successfully!\n\n"
                    f"Payment Mode: {selected_mode}\n"
                    f"Total Amount: ₹{total_amount:,.2f}\n"
                    "Status: Paid"
                ),
                parent=payment_window
            )

            return True

        except Exception as error:

            if connection:

                connection.rollback()

            messagebox.showerror(
                "Database Error",
                (
                    "Could not complete payment.\n\n"
                    f"{error}"
                ),
                parent=payment_window
            )

            return False

        finally:

            if cursor:

                cursor.close()

            if connection:

                connection.close()

    # =====================================================
    # BUTTON FRAME
    # =====================================================

    button_frame = ctk.CTkFrame(
        main_frame,
        fg_color="transparent"
    )

    button_frame.pack(
        pady=15
    )

    # =====================================================
    # PAY NOW BUTTON
    # =====================================================

    # =====================================================
    # AFTER PAYMENT: SHOW THE BOOKING CONFIRMATION PAGE
    # =====================================================

    def open_confirmation():

        connection = None
        cursor = None
        user_id = None

        try:

            connection = connect_database()
            cursor = connection.cursor()

            cursor.execute(
                "SELECT User_ID FROM booking WHERE Booking_ID = %s",
                (booking_id,)
            )

            row = cursor.fetchone()

            if row:
                user_id = row[0]

        except Exception:

            return

        finally:

            if cursor:
                cursor.close()

            if connection:
                connection.close()

        if user_id is None:
            return

        # Find the first window of this booking chain
        # (travel page) and the login window above it.

        top = payment_window

        while isinstance(top.master, ctk.CTkToplevel):
            top = top.master

        root = top.master

        try:

            top.destroy()

            payment_confirmation_page(
                user_id,
                root
            )

        except Exception:

            root.deiconify()

    def pay_and_finish():

        if save_payment():

            payment_window.after(
                300,
                open_confirmation
            )

    pay_button = ctk.CTkButton(
        button_frame,
        text="PAY NOW",
        width=220,
        height=45,
        font=(theme.FONT, 17, "bold"),
        command=pay_and_finish
    )

    pay_button.pack(
        pady=5
    )

    # =====================================================
    # CLOSE BUTTON
    # =====================================================

    close_button = ctk.CTkButton(
        button_frame,
        text="CLOSE",
        width=160,
        height=40,
        command=lambda: close_window()
    )

    close_button.pack(
        pady=5
    )

    # =====================================================
    # CLOSE WINDOW
    # =====================================================

    def close_window():

        payment_window.destroy()

        parent.deiconify()

    payment_window.protocol(
        "WM_DELETE_WINDOW",
        close_window
    )

    # =====================================================
    # LOAD DATA
    # =====================================================

    load_costs()

    load_existing_payment()