import customtkinter as ctk
import theme
from tkinter import messagebox

from database import connect_database


# =========================================================
# PAYMENT CONFIRMATION PAGE
# =========================================================

def payment_confirmation_page(user_id, parent):

    parent.withdraw()

    confirmation_window = ctk.CTkToplevel(parent)

    confirmation_window.title("Booking Confirmation")
    confirmation_window.state("zoomed")
    confirmation_window.resizable(True, True)

    # =====================================================
    # BOTTOM BUTTON BAR (always visible)
    # =====================================================

    bottom_bar = ctk.CTkFrame(
        confirmation_window,
        height=80,
        corner_radius=0
    )

    bottom_bar.pack(
        side="bottom",
        fill="x"
    )

    bottom_buttons = ctk.CTkFrame(
        bottom_bar,
        fg_color="transparent",
        border_width=0
    )

    bottom_buttons.pack(pady=15)

    # =====================================================
    # SCROLLABLE CONTENT
    # =====================================================

    body = ctk.CTkScrollableFrame(
        confirmation_window,
        fg_color="transparent"
    )

    body.pack(
        fill="both",
        expand=True
    )

    # =====================================================
    # TITLE
    # =====================================================

    title_label = ctk.CTkLabel(
        body,
        text="BOOKING CONFIRMATION",
        font=(theme.FONT, 30, "bold"),
        text_color=theme.PRIMARY_DARK
    )

    title_label.pack(pady=30)

    # =====================================================
    # STATUS
    # =====================================================

    status_label = ctk.CTkLabel(
        body,
        text="",
        font=(theme.FONT, 22, "bold"),
        text_color=theme.PRIMARY_DARK
    )

    status_label.pack(pady=15)

    # =====================================================
    # INFORMATION FRAME
    # =====================================================

    info_frame = ctk.CTkFrame(
        body,
        width=600
    )

    info_frame.pack(
        pady=20,
        padx=20
    )

    # =====================================================
    # BOOKING DETAILS
    # =====================================================

    booking_label = ctk.CTkLabel(
        info_frame,
        text="",
        font=(theme.FONT, 17),
        justify="left"
    )

    booking_label.pack(
        padx=30,
        pady=25
    )

    # =====================================================
    # PAYMENT DETAILS
    # =====================================================

    payment_label = ctk.CTkLabel(
        info_frame,
        text="",
        font=(theme.FONT, 17),
        justify="left"
    )

    payment_label.pack(
        padx=30,
        pady=15
    )

    # =====================================================
    # ADMIN STATUS
    # =====================================================

    admin_status_label = ctk.CTkLabel(
        body,
        text="",
        font=(theme.FONT, 18, "bold"),
        text_color=theme.PRIMARY_DARK
    )

    admin_status_label.pack(pady=15)

    # =====================================================
    # CANCEL BOOKING
    # =====================================================

    def cancel_booking():

        answer = messagebox.askyesno(
            "Cancel Booking",
            "Are you sure you want to cancel this booking?",
            parent=confirmation_window
        )

        if not answer:
            return

        connection = None
        cursor = None

        try:

            connection = connect_database()
            cursor = connection.cursor()

            # ---------------------------------------------
            # FIND LATEST PAID BOOKING
            # ---------------------------------------------

            cursor.execute(
                """
                SELECT
                    b.Booking_ID,
                    p.Payment_ID
                FROM booking b
                INNER JOIN payment p
                    ON b.Booking_ID = p.Booking_ID
                WHERE b.User_ID = %s
                AND p.Payment_Status = 'Paid'
                AND p.Admin_Status IN ('Pending', 'Confirmed')
                ORDER BY p.Payment_ID DESC
                LIMIT 1
                """,
                (user_id,)
            )

            result = cursor.fetchone()

            if not result:

                messagebox.showwarning(
                    "No Booking",
                    "There is no active booking to cancel.",
                    parent=confirmation_window
                )

                return

            booking_id = result[0]
            payment_id = result[1]

            # ---------------------------------------------
            # CANCEL BOOKING
            # ---------------------------------------------

            cursor.execute(
                """
                UPDATE booking
                SET Booking_Status = 'Cancelled'
                WHERE Booking_ID = %s
                """,
                (booking_id,)
            )

            # ---------------------------------------------
            # UPDATE PAYMENT STATUS
            # ---------------------------------------------

            cursor.execute(
                """
                UPDATE payment
                SET Admin_Status = 'Cancelled'
                WHERE Payment_ID = %s
                """,
                (payment_id,)
            )

            connection.commit()

            messagebox.showinfo(
                "Booking Cancelled",
                "Your booking has been cancelled successfully.",
                parent=confirmation_window
            )

            confirmation_window.destroy()
            parent.deiconify()

        except Exception as error:

            if connection:
                connection.rollback()

            messagebox.showerror(
                "Database Error",
                f"Could not cancel booking.\n\n{error}",
                parent=confirmation_window
            )

        finally:

            if cursor:
                cursor.close()

            if connection:
                connection.close()

    # =====================================================
    # CANCEL BUTTON
    # =====================================================

    cancel_button = ctk.CTkButton(
        bottom_buttons,
        text="CANCEL BOOKING",
        width=220,
        height=45,
        font=(theme.FONT, 17, "bold"),
        fg_color=theme.DANGER,
        hover_color=theme.DANGER_HOVER,
        command=cancel_booking
    )

    cancel_button.pack(
        side="left",
        padx=10
    )

    # =====================================================
    # CLOSE / LOGOUT
    # =====================================================

    def close_window():

        confirmation_window.destroy()
        parent.deiconify()

    confirmation_window.protocol(
        "WM_DELETE_WINDOW",
        close_window
    )

    back_button = ctk.CTkButton(
        bottom_buttons,
        text="BACK TO LOGIN",
        width=200,
        height=45,
        font=(theme.FONT, 17, "bold"),
        fg_color=theme.NEUTRAL,
        hover_color=theme.NEUTRAL_HOVER,
        command=close_window
    )

    back_button.pack(
        side="left",
        padx=10
    )

    # =====================================================
    # LOAD USER BOOKING
    # =====================================================

    def load_booking():

        connection = None
        cursor = None

        try:

            connection = connect_database()
            cursor = connection.cursor()

            cursor.execute(
                """
                SELECT
                    b.Booking_ID,
                    b.Travel_Date,
                    b.Return_Date,
                    b.Transport_Mode,
                    b.No_of_Travellers,
                    b.Booking_Status,

                    p.Transportation_Cost,
                    p.Stay_Cost,
                    p.Food_Cost,
                    p.Place_Cost,
                    p.Total_Amount,
                    p.Payment_Mode,
                    p.Payment_Status,
                    p.Admin_Status,
                    p.Payment_Date

                FROM booking b

                INNER JOIN payment p
                    ON b.Booking_ID = p.Booking_ID

                WHERE b.User_ID = %s

                ORDER BY p.Payment_ID DESC

                LIMIT 1
                """,
                (user_id,)
            )

            result = cursor.fetchone()

            if not result:

                status_label.configure(
                    text="No payment information found."
                )

                cancel_button.configure(
                    state="disabled"
                )

                return

            (
                booking_id,
                travel_date,
                return_date,
                transport_mode,
                travellers,
                booking_status,

                transportation_cost,
                stay_cost,
                food_cost,
                place_cost,
                total_amount,
                payment_mode,
                payment_status,
                admin_status,
                payment_date

            ) = result

            # =================================================
            # STATUS
            # =================================================

            if admin_status == "Confirmed":

                status_label.configure(
                    text="✓ BOOKING CONFIRMED",
                    text_color=theme.SUCCESS
                )

            elif admin_status == "Rejected":

                status_label.configure(
                    text="BOOKING REJECTED BY ADMIN",
                    text_color=theme.DANGER
                )

                cancel_button.configure(
                    state="disabled"
                )

            elif admin_status == "Cancelled":

                status_label.configure(
                    text="BOOKING CANCELLED",
                    text_color=theme.DANGER
                )

                cancel_button.configure(
                    state="disabled"
                )

            else:

                status_label.configure(
                    text="PAYMENT RECEIVED - WAITING FOR ADMIN",
                    text_color=theme.WARNING
                )

            # =================================================
            # BOOKING DETAILS
            # =================================================

            receipt_text = ""

            try:

                cursor.execute(
                    """
                    SELECT r.Receipt_Number
                    FROM receipt r
                    INNER JOIN payment p
                        ON r.Payment_ID = p.Payment_ID
                    WHERE p.Booking_ID = %s
                    ORDER BY r.Receipt_ID DESC
                    LIMIT 1
                    """,
                    (booking_id,)
                )

                receipt_row = cursor.fetchone()

                if receipt_row:
                    receipt_text = (
                        f"\n\nReceipt No: {receipt_row[0]}"
                    )

            except Exception:

                receipt_text = ""

            booking_text = (
                f"Booking ID: {booking_id}\n\n"
                f"Travel Date: {travel_date}\n"
                f"Return Date: {return_date}\n"
                f"Transport: {transport_mode}\n"
                f"Number of Travellers: {travellers}\n"
                f"Booking Status: {booking_status}"
                f"{receipt_text}"
            )

            booking_label.configure(
                text=booking_text
            )

            # =================================================
            # PAYMENT DETAILS
            # =================================================

            payment_text = (
                f"Transportation Cost: ₹{float(transportation_cost or 0):,.2f}\n"
                f"Stay Cost: ₹{float(stay_cost or 0):,.2f}\n"
                f"Food Cost: ₹{float(food_cost or 0):,.2f}\n"
                f"Place Cost: ₹{float(place_cost or 0):,.2f}\n\n"
                f"TOTAL AMOUNT: ₹{float(total_amount or 0):,.2f}\n\n"
                f"Payment Mode: {payment_mode}\n"
                f"Payment Status: {payment_status}\n"
                f"Payment Date: {payment_date}"
            )

            payment_label.configure(
                text=payment_text
            )

            # =================================================
            # ADMIN STATUS
            # =================================================

            admin_status_label.configure(
                text=f"Admin Status: {admin_status}"
            )

        except Exception as error:

            messagebox.showerror(
                "Database Error",
                f"Could not load booking details.\n\n{error}",
                parent=confirmation_window
            )

        finally:

            if cursor:
                cursor.close()

            if connection:
                connection.close()

    # =====================================================
    # LOAD
    # =====================================================

    load_booking()