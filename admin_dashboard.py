import customtkinter as ctk
import theme
from tkinter import messagebox
from tkinter import ttk

from database import connect_database


# =========================================================
# ADMIN DASHBOARD
# =========================================================

def admin_dashboard(parent):

    theme.style_treeview()

    parent.withdraw()

    dashboard = ctk.CTkToplevel(parent)

    dashboard.title("Admin Dashboard")
    dashboard.state("zoomed")
    dashboard.resizable(True, True)

    # =====================================================
    # TITLE
    # =====================================================

    title = ctk.CTkLabel(
        dashboard,
        text="ADMIN DASHBOARD",
        font=(theme.FONT, 30, "bold"),
        text_color=theme.PRIMARY_DARK
    )

    title.pack(pady=20)

    subtitle = ctk.CTkLabel(
        dashboard,
        text="View users, bookings, payment details and confirm payments.",
        font=(theme.FONT, 15)
    )

    subtitle.pack(pady=5)

    # =====================================================
    # USER SECTION
    # =====================================================

    user_frame = ctk.CTkFrame(dashboard)

    user_frame.pack(
        fill="x",
        padx=25,
        pady=15
    )

    user_title = ctk.CTkLabel(
        user_frame,
        text="REGISTERED USERS",
        font=(theme.FONT, 20, "bold"),
        text_color=theme.PRIMARY_DARK
    )

    user_title.pack(pady=10)

    # =====================================================
    # USER TABLE
    # =====================================================

    user_table_frame = ctk.CTkFrame(
        user_frame,
        fg_color="transparent"
    )

    user_table_frame.pack(
        fill="x",
        padx=15,
        pady=10
    )

    user_columns = (
        "User ID",
        "Name",
        "Age",
        "Gender",
        "Phone",
        "Address",
        "Email"
    )

    user_tree = ttk.Treeview(
        user_table_frame,
        columns=user_columns,
        show="headings",
        height=4
    )

    for column in user_columns:

        user_tree.heading(
            column,
            text=column
        )

        user_tree.column(
            column,
            width=130,
            anchor="center"
        )

    user_tree.column(
        "User ID",
        width=80
    )

    user_tree.column(
        "Name",
        width=150
    )

    user_tree.column(
        "Address",
        width=220
    )

    user_tree.column(
        "Email",
        width=220
    )

    user_tree.pack(
        side="left",
        fill="x",
        expand=True
    )

    user_scroll = ttk.Scrollbar(
        user_table_frame,
        orient="vertical",
        command=user_tree.yview
    )

    user_scroll.pack(
        side="right",
        fill="y"
    )

    user_tree.configure(
        yscrollcommand=user_scroll.set
    )

    # =====================================================
    # BOOKING HISTORY SECTION
    # =====================================================

    history_title = ctk.CTkLabel(
        dashboard,
        text="BOOKING & PAYMENT HISTORY",
        font=(theme.FONT, 20, "bold"),
        text_color=theme.PRIMARY_DARK
    )

    history_title.pack(
        pady=(15, 5)
    )

    history_frame = ctk.CTkFrame(dashboard)

    history_frame.pack(
        fill="both",
        expand=True,
        padx=25,
        pady=10
    )

    # =====================================================
    # HISTORY TABLE
    # =====================================================

    history_table_frame = ctk.CTkFrame(
        history_frame,
        fg_color="transparent"
    )

    history_table_frame.pack(
        fill="both",
        expand=True,
        padx=15,
        pady=15
    )

    history_columns = (
        "Booking ID",
        "User ID",
        "User Name",
        "Travel Date",
        "Return Date",
        "Transport",
        "Travellers",
        "Booking Status",
        "Total Amount",
        "Payment Mode",
        "Payment Status",
        "Admin Status"
    )

    history_tree = ttk.Treeview(
        history_table_frame,
        columns=history_columns,
        show="headings"
    )

    for column in history_columns:

        history_tree.heading(
            column,
            text=column
        )

        history_tree.column(
            column,
            width=120,
            anchor="center"
        )

    history_tree.column(
        "Booking ID",
        width=90
    )

    history_tree.column(
        "User ID",
        width=80
    )

    history_tree.column(
        "User Name",
        width=140
    )

    history_tree.column(
        "Travel Date",
        width=110
    )

    history_tree.column(
        "Return Date",
        width=110
    )

    history_tree.column(
        "Transport",
        width=120
    )

    history_tree.column(
        "Booking Status",
        width=120
    )

    history_tree.column(
        "Total Amount",
        width=120
    )

    history_tree.column(
        "Payment Mode",
        width=120
    )

    history_tree.column(
        "Payment Status",
        width=120
    )

    history_tree.column(
        "Admin Status",
        width=120
    )

    history_tree.pack(
        side="left",
        fill="both",
        expand=True
    )

    history_vertical_scroll = ttk.Scrollbar(
        history_table_frame,
        orient="vertical",
        command=history_tree.yview
    )

    history_vertical_scroll.pack(
        side="right",
        fill="y"
    )

    history_horizontal_scroll = ttk.Scrollbar(
        history_frame,
        orient="horizontal",
        command=history_tree.xview
    )

    history_horizontal_scroll.pack(
        side="bottom",
        fill="x",
        padx=15
    )

    history_tree.configure(
        yscrollcommand=history_vertical_scroll.set,
        xscrollcommand=history_horizontal_scroll.set
    )

    # =====================================================
    # BUTTON FRAME
    # =====================================================

    button_frame = ctk.CTkFrame(
        dashboard,
        fg_color="transparent"
    )

    # Packed at the BOTTOM and before the tables, so the
    # CONFIRM / REJECT buttons are always visible on any screen size.

    button_frame.pack(
        side="bottom",
        pady=15,
        before=user_frame
    )

    # =====================================================
    # LOAD USERS
    # =====================================================

    def load_users():

        # Clear table

        for item in user_tree.get_children():

            user_tree.delete(item)

        connection = None
        cursor = None

        try:

            connection = connect_database()
            cursor = connection.cursor()

            query = """
                SELECT
                    User_ID,
                    Name,
                    Age,
                    Gender,
                    Phone,
                    Address,
                    Email
                FROM `user`
                ORDER BY User_ID DESC
            """

            cursor.execute(query)

            users = cursor.fetchall()

            for user in users:

                user_tree.insert(
                    "",
                    "end",
                    values=user
                )

        except Exception as error:

            messagebox.showerror(
                "Database Error",
                f"Could not load users.\n\n{error}",
                parent=dashboard
            )

        finally:

            if cursor:
                cursor.close()

            if connection:
                connection.close()

    # =====================================================
    # LOAD BOOKING HISTORY
    # =====================================================

    def load_history():

        # Clear table

        for item in history_tree.get_children():

            history_tree.delete(item)

        connection = None
        cursor = None

        try:

            connection = connect_database()
            cursor = connection.cursor()

            query = """
                SELECT
                    b.Booking_ID,
                    b.User_ID,
                    u.Name,
                    b.Travel_Date,
                    b.Return_Date,
                    b.Transport_Mode,
                    b.No_of_Travellers,
                    b.Booking_Status,

                    COALESCE(
                        p.Total_Amount,
                        0
                    ) AS Total_Amount,

                    COALESCE(
                        p.Payment_Mode,
                        '-'
                    ) AS Payment_Mode,

                    COALESCE(
                        p.Payment_Status,
                        'Pending'
                    ) AS Payment_Status,

                    COALESCE(
                        p.Admin_Status,
                        'Pending'
                    ) AS Admin_Status

                FROM booking b

                INNER JOIN `user` u
                    ON b.User_ID = u.User_ID

                LEFT JOIN payment p
                    ON b.Booking_ID = p.Booking_ID

                ORDER BY b.Booking_ID DESC
            """

            cursor.execute(query)

            records = cursor.fetchall()

            for record in records:

                history_tree.insert(
                    "",
                    "end",
                    values=record
                )

        except Exception as error:

            messagebox.showerror(
                "Database Error",
                f"Could not load booking history.\n\n{error}",
                parent=dashboard
            )

        finally:

            if cursor:
                cursor.close()

            if connection:
                connection.close()

    # =====================================================
    # CONFIRM PAYMENT
    # =====================================================

    def decide_payment(action):

        # action is "confirm" or "reject"

        selected = history_tree.selection()

        if not selected:

            messagebox.showwarning(
                "Select Booking",
                "Please select a booking from the history table.",
                parent=dashboard
            )

            return

        item = history_tree.item(
            selected[0]
        )

        values = item["values"]

        booking_id = values[0]
        user_name = values[2]
        payment_status = values[10]
        admin_status = values[11]

        # -------------------------------------------------
        # CHECK PAYMENT
        # -------------------------------------------------

        if payment_status != "Paid":

            messagebox.showwarning(
                "Payment Not Completed",
                "The user has not completed the payment yet.",
                parent=dashboard
            )

            return

        # -------------------------------------------------
        # ONLY PENDING BOOKINGS CAN BE CONFIRMED / REJECTED
        # -------------------------------------------------

        if admin_status != "Pending":

            messagebox.showinfo(
                "Already Processed",
                f"This booking is already {admin_status}.\n\n"
                "Only bookings waiting for approval "
                "can be confirmed or rejected.",
                parent=dashboard
            )

            return

        # -------------------------------------------------
        # ASK ADMIN
        # -------------------------------------------------

        if action == "confirm":
            title_text = "Confirm Booking"
            question = "Do you want to CONFIRM this booking?"
        else:
            title_text = "Reject Booking"
            question = "Do you want to REJECT this booking?"

        result = messagebox.askyesno(
            title_text,
            f"User: {user_name}\n"
            f"Booking ID: {booking_id}\n\n"
            f"{question}",
            parent=dashboard
        )

        if not result:

            return

        connection = None
        cursor = None

        try:

            connection = connect_database()
            cursor = connection.cursor()

            cursor.execute(
                """
                SELECT Payment_ID
                FROM payment
                WHERE Booking_ID = %s
                AND Payment_Status = 'Paid'
                AND Admin_Status = 'Pending'
                ORDER BY Payment_ID DESC
                LIMIT 1
                """,
                (booking_id,)
            )

            row = cursor.fetchone()

            if not row:

                messagebox.showwarning(
                    "Not Available",
                    "This booking was changed by someone else "
                    "(for example the user cancelled it).\n\n"
                    "The list will be refreshed.",
                    parent=dashboard
                )

                load_history()

                return

            payment_id = row[0]

            if action == "confirm":

                cursor.execute(
                    """
                    UPDATE payment
                    SET Admin_Status = 'Confirmed'
                    WHERE Payment_ID = %s
                    """,
                    (payment_id,)
                )

                # -----------------------------------------
                # CREATE RECEIPT (once per payment)
                # -----------------------------------------

                try:

                    cursor.execute(
                        """
                        SELECT Receipt_ID
                        FROM receipt
                        WHERE Payment_ID = %s
                        LIMIT 1
                        """,
                        (payment_id,)
                    )

                    if not cursor.fetchone():

                        cursor.execute(
                            """
                            INSERT INTO receipt
                            (
                                Payment_ID,
                                Receipt_Number,
                                Sent_To_User
                            )
                            VALUES (%s, %s, 1)
                            """,
                            (
                                payment_id,
                                f"RCPT{int(payment_id):06d}"
                            )
                        )

                except Exception:
                    pass

                done_message = (
                    "Booking confirmed successfully.\n\n"
                    "The user can now see the confirmation."
                )

            else:

                cursor.execute(
                    """
                    UPDATE payment
                    SET Admin_Status = 'Rejected'
                    WHERE Payment_ID = %s
                    """,
                    (payment_id,)
                )

                cursor.execute(
                    """
                    UPDATE booking
                    SET Booking_Status = 'Cancelled'
                    WHERE Booking_ID = %s
                    """,
                    (booking_id,)
                )

                done_message = (
                    "Booking rejected.\n\n"
                    "The user will be told at next login and "
                    "can make a new booking."
                )

            connection.commit()

            messagebox.showinfo(
                "Done",
                done_message,
                parent=dashboard
            )

            load_history()

        except Exception as error:

            if connection:
                connection.rollback()

            messagebox.showerror(
                "Database Error",
                f"Could not update booking.\n\n{error}",
                parent=dashboard
            )

        finally:

            if cursor:
                cursor.close()

            if connection:
                connection.close()

    def confirm_payment():

        decide_payment("confirm")

    def reject_payment():

        decide_payment("reject")

    # =====================================================
    # REFRESH
    # =====================================================

    def refresh_dashboard():

        load_users()
        load_history()

    # =====================================================
    # VIEW USER HISTORY
    # =====================================================

    def view_selected_user_history():

        selected = user_tree.selection()

        if not selected:

            messagebox.showwarning(
                "Select User",
                "Please select a user first.",
                parent=dashboard
            )

            return

        item = user_tree.item(
            selected[0]
        )

        values = item["values"]

        user_id = values[0]
        user_name = values[1]

        # -------------------------------------------------
        # CREATE USER HISTORY WINDOW
        # -------------------------------------------------

        history_window = ctk.CTkToplevel(
            dashboard
        )

        history_window.title(
            f"History - {user_name}"
        )

        history_window.geometry(
            "1200x650"
        )

        history_window.transient(
            dashboard
        )

        title = ctk.CTkLabel(
            history_window,
            text=f"{user_name} - BOOKING HISTORY",
            font=(theme.FONT, 24, "bold"),
        text_color=theme.PRIMARY_DARK
        )

        title.pack(
            pady=20
        )

        info = ctk.CTkLabel(
            history_window,
            text=(
                f"User ID: {user_id}    |    "
                f"Email: {values[6]}    |    "
                f"Phone: {values[4]}"
            ),
            font=(theme.FONT, 14)
        )

        info.pack(
            pady=5
        )

        table_frame = ctk.CTkFrame(
            history_window,
            fg_color="transparent"
        )

        table_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=20
        )

        columns = (
            "Booking ID",
            "Travel Date",
            "Return Date",
            "Transport",
            "Travellers",
            "Booking Status",
            "Amount",
            "Payment Mode",
            "Payment Status",
            "Admin Status"
        )

        tree = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings"
        )

        for column in columns:

            tree.heading(
                column,
                text=column
            )

            tree.column(
                column,
                width=110,
                anchor="center"
            )

        tree.pack(
            side="left",
            fill="both",
            expand=True
        )

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=tree.yview
        )

        scrollbar.pack(
            side="right",
            fill="y"
        )

        tree.configure(
            yscrollcommand=scrollbar.set
        )

        connection = None
        cursor = None

        try:

            connection = connect_database()
            cursor = connection.cursor()

            query = """
                SELECT
                    b.Booking_ID,
                    b.Travel_Date,
                    b.Return_Date,
                    b.Transport_Mode,
                    b.No_of_Travellers,
                    b.Booking_Status,

                    COALESCE(
                        p.Total_Amount,
                        0
                    ),

                    COALESCE(
                        p.Payment_Mode,
                        '-'
                    ),

                    COALESCE(
                        p.Payment_Status,
                        'Pending'
                    ),

                    COALESCE(
                        p.Admin_Status,
                        'Pending'
                    )

                FROM booking b

                LEFT JOIN payment p
                    ON b.Booking_ID = p.Booking_ID

                WHERE b.User_ID = %s

                ORDER BY b.Booking_ID DESC
            """

            cursor.execute(
                query,
                (user_id,)
            )

            records = cursor.fetchall()

            if not records:

                messagebox.showinfo(
                    "No History",
                    "This user has no booking history.",
                    parent=history_window
                )

            for record in records:

                tree.insert(
                    "",
                    "end",
                    values=record
                )

        except Exception as error:

            messagebox.showerror(
                "Database Error",
                f"Could not load user history.\n\n{error}",
                parent=history_window
            )

        finally:

            if cursor:
                cursor.close()

            if connection:
                connection.close()

    # =====================================================
    # BUTTONS
    # =====================================================

    confirm_button = ctk.CTkButton(
        button_frame,
        text="CONFIRM",
        width=150,
        height=40,
        font=(theme.FONT, 15, "bold"),
        fg_color=theme.SUCCESS,
        hover_color="#166534",
        command=confirm_payment
    )

    confirm_button.pack(
        side="left",
        padx=10
    )

    reject_button = ctk.CTkButton(
        button_frame,
        text="REJECT",
        width=150,
        height=40,
        font=(theme.FONT, 15, "bold"),
        fg_color=theme.ACCENT,
        hover_color="#EA580C",
        command=reject_payment
    )

    reject_button.pack(
        side="left",
        padx=10
    )

    user_history_button = ctk.CTkButton(
        button_frame,
        text="VIEW USER HISTORY",
        width=200,
        height=40,
        font=(theme.FONT, 15, "bold"),
        command=view_selected_user_history
    )

    user_history_button.pack(
        side="left",
        padx=10
    )

    refresh_button = ctk.CTkButton(
        button_frame,
        text="REFRESH",
        width=150,
        height=40,
        command=refresh_dashboard
    )

    refresh_button.pack(
        side="left",
        padx=10
    )

    # =====================================================
    # CLOSE
    # =====================================================

    def close_dashboard():

        dashboard.destroy()

        parent.deiconify()

    close_button = ctk.CTkButton(
        button_frame,
        text="LOGOUT",
        width=150,
        height=40,
        fg_color=theme.DANGER,
        hover_color=theme.DANGER_HOVER,
        command=close_dashboard
    )

    close_button.pack(
        side="left",
        padx=10
    )

    dashboard.protocol(
        "WM_DELETE_WINDOW",
        close_dashboard
    )

    # =====================================================
    # LOAD DATA
    # =====================================================

    load_users()
    load_history()