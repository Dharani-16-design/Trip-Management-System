import re

import customtkinter as ctk
import theme
from tkinter import messagebox

from database import connect_database
from travel import travel_page
from admin_dashboard import admin_dashboard
from payment_confirmation import payment_confirmation_page


# =========================================================
# USER REGISTRATION PAGE
# =========================================================

def register_page():

    app.withdraw()

    register_window = ctk.CTkToplevel(app)

    register_window.title("User Registration")
    register_window.geometry("700x700")

    # can be maximised / minimised / resized
    register_window.resizable(True, True)
    register_window.minsize(480, 520)

    # all fields live in a scrollable area, so the form is
    # always usable even when the window is small
    form = ctk.CTkScrollableFrame(
        register_window,
        fg_color="transparent"
    )

    form.pack(
        fill="both",
        expand=True,
        padx=10,
        pady=10
    )

    # -----------------------------------------------------
    # TITLE
    # -----------------------------------------------------

    title_label = ctk.CTkLabel(
        form,
        text="USER REGISTRATION",
        font=(theme.FONT, 28, "bold"),
        text_color=theme.PRIMARY_DARK
    )

    title_label.pack(pady=25)

    # -----------------------------------------------------
    # NAME
    # -----------------------------------------------------

    name_entry = ctk.CTkEntry(
        form,
        placeholder_text="Name",
        width=350,
        height=40
    )

    name_entry.pack(pady=8)

    # -----------------------------------------------------
    # AGE
    # -----------------------------------------------------

    age_entry = ctk.CTkEntry(
        form,
        placeholder_text="Age",
        width=350,
        height=40
    )

    age_entry.pack(pady=8)

    # only digits, at most 3 (age 1 to 120)

    def limit_age(event=None):

        text = age_entry.get()

        cleaned = "".join(
            ch for ch in text if ch.isdigit()
        )[:3]

        if cleaned != text:

            age_entry.delete(0, "end")
            age_entry.insert(0, cleaned)

    age_entry.bind("<KeyRelease>", limit_age)

    # -----------------------------------------------------
    # GENDER
    # -----------------------------------------------------

    gender_box = ctk.CTkComboBox(
        form,
        values=[
            "Male",
            "Female",
            "Other"
        ],
        width=350,
        height=40
    )

    gender_box.set("Select Gender")
    gender_box.pack(pady=8)

    # -----------------------------------------------------
    # PHONE
    # -----------------------------------------------------

    phone_entry = ctk.CTkEntry(
        form,
        placeholder_text="Phone Number (10 digits)",
        width=350,
        height=40
    )

    phone_entry.pack(pady=8)

    # only digits can be typed, never more than 10

    def limit_phone(event=None):

        text = phone_entry.get()

        cleaned = "".join(
            ch for ch in text if ch.isdigit()
        )[:10]

        if cleaned != text:

            phone_entry.delete(0, "end")
            phone_entry.insert(0, cleaned)

    phone_entry.bind("<KeyRelease>", limit_phone)

    # -----------------------------------------------------
    # ADDRESS
    # -----------------------------------------------------

    address_entry = ctk.CTkEntry(
        form,
        placeholder_text="Address",
        width=350,
        height=40
    )

    address_entry.pack(pady=8)

    # -----------------------------------------------------
    # EMAIL
    # -----------------------------------------------------

    email_entry = ctk.CTkEntry(
        form,
        placeholder_text="Email",
        width=350,
        height=40
    )

    email_entry.pack(pady=8)

    # -----------------------------------------------------
    # PASSWORD
    # -----------------------------------------------------

    password_entry = ctk.CTkEntry(
        form,
        placeholder_text="Password",
        show="*",
        width=350,
        height=40
    )

    password_entry.pack(pady=8)

    # =====================================================
    # SAVE USER
    # =====================================================

    def save_user():

        name = name_entry.get().strip()
        age = age_entry.get().strip()
        gender = gender_box.get()
        phone = phone_entry.get().strip()
        address = address_entry.get().strip()
        email = email_entry.get().strip()
        password = password_entry.get()

        # -------------------------------------------------
        # VALIDATE EMPTY FIELDS
        # -------------------------------------------------

        if (
            name == ""
            or age == ""
            or gender == "Select Gender"
            or phone == ""
            or address == ""
            or email == ""
            or password == ""
        ):

            messagebox.showwarning(
                "Missing Information",
                "Please fill in all the fields.",
                parent=register_window
            )

            return

        # -------------------------------------------------
        # VALIDATE AGE
        # -------------------------------------------------

        try:

            age = int(age)

            if age <= 0:
                raise ValueError

        except ValueError:

            messagebox.showwarning(
                "Invalid Age",
                "Age must be a valid number.",
                parent=register_window
            )

            return

        if age > 120:

            messagebox.showwarning(
                "Invalid Age",
                "Please enter a realistic age (1 to 120).",
                parent=register_window
            )

            return

        if gender not in ("Male", "Female", "Other"):

            messagebox.showwarning(
                "Invalid Gender",
                "Please select Male, Female or Other.",
                parent=register_window
            )

            return

        if not re.fullmatch(r"\d{10}", phone):

            messagebox.showwarning(
                "Invalid Phone",
                "Phone number must be exactly 10 digits.",
                parent=register_window
            )

            return

        if not re.fullmatch(
            r"[\w.+-]+@[\w-]+(\.[\w-]+)+",
            email
        ):

            messagebox.showwarning(
                "Invalid Email",
                "Please enter a valid email address.\n\n"
                "Example: name@gmail.com",
                parent=register_window
            )

            return

        connection = None
        cursor = None

        try:

            connection = connect_database()
            cursor = connection.cursor()

            # -------------------------------------------------
            # CHECK EXISTING EMAIL
            # -------------------------------------------------

            check_query = """
                SELECT User_ID
                FROM `user`
                WHERE Email = %s
            """

            cursor.execute(
                check_query,
                (email,)
            )

            existing_user = cursor.fetchone()

            if existing_user:

                messagebox.showerror(
                    "Registration Failed",
                    "This email is already registered.\n\n"
                    "Please login using this email.",
                    parent=register_window
                )

                return

            # -------------------------------------------------
            # CHECK EXISTING PHONE
            # -------------------------------------------------

            cursor.execute(
                """
                SELECT User_ID
                FROM `user`
                WHERE Phone = %s
                """,
                (phone,)
            )

            if cursor.fetchone():

                messagebox.showerror(
                    "Registration Failed",
                    "This phone number is already registered.",
                    parent=register_window
                )

                return

            # -------------------------------------------------
            # INSERT USER
            # -------------------------------------------------

            insert_query = """
                INSERT INTO `user`
                (
                    Name,
                    Age,
                    Gender,
                    Phone,
                    Address,
                    Email,
                    Password
                )
                VALUES (%s, %s, %s, %s, %s, %s, %s)
            """

            values = (
                name,
                age,
                gender,
                phone,
                address,
                email,
                password
            )

            cursor.execute(
                insert_query,
                values
            )

            connection.commit()

            messagebox.showinfo(
                "Registration Successful",
                "User registered successfully!\n\n"
                "You can now login.",
                parent=register_window
            )

            # -------------------------------------------------
            # CLEAR FIELDS
            # -------------------------------------------------

            name_entry.delete(0, "end")
            age_entry.delete(0, "end")
            phone_entry.delete(0, "end")
            address_entry.delete(0, "end")
            email_entry.delete(0, "end")
            password_entry.delete(0, "end")

            gender_box.set("Select Gender")

        except Exception as error:

            if connection:
                connection.rollback()

            messagebox.showerror(
                "Database Error",
                f"Could not register user.\n\n{error}",
                parent=register_window
            )

        finally:

            if cursor:
                cursor.close()

            if connection:
                connection.close()

    # =====================================================
    # SAVE BUTTON
    # =====================================================

    save_button = ctk.CTkButton(
        form,
        text="SAVE",
        width=350,
        height=40,
        command=save_user
    )

    save_button.pack(pady=25)

    # =====================================================
    # CLOSE REGISTRATION
    # =====================================================

    def close_registration():

        register_window.destroy()
        app.deiconify()

    register_window.protocol(
        "WM_DELETE_WINDOW",
        close_registration
    )


# =========================================================
# LOGIN FUNCTION
# =========================================================

def login():

    selected_type = login_type_box.get()

    username = username_entry.get().strip()
    password = login_password_entry.get()

    # =====================================================
    # CHECK LOGIN TYPE
    # =====================================================

    if selected_type == "Select Login Type":

        messagebox.showwarning(
            "Warning",
            "Please select Admin or User.",
            parent=app
        )

        return

    # =====================================================
    # CHECK USERNAME / PASSWORD
    # =====================================================

    if username == "" or password == "":

        messagebox.showwarning(
            "Warning",
            "Please enter username/email and password.",
            parent=app
        )

        return

    connection = None
    cursor = None

    try:

        connection = connect_database()
        cursor = connection.cursor()

        # =================================================
        # ADMIN LOGIN
        # =================================================

        if selected_type == "Admin":

            query = """
                SELECT *
                FROM `admin`
                WHERE Username = %s
                AND Password = %s
            """

            cursor.execute(
                query,
                (username, password)
            )

            result = cursor.fetchone()

            if result:

                messagebox.showinfo(
                    "Login Successful",
                    "Welcome Admin!",
                    parent=app
                )

                # -------------------------------------------------
                # OPEN ADMIN DASHBOARD
                # -------------------------------------------------

                admin_dashboard(app)

            else:

                messagebox.showerror(
                    "Login Failed",
                    "Invalid Admin username or password.",
                    parent=app
                )

        # =================================================
        # USER LOGIN
        # =================================================

        elif selected_type == "User":

            query = """
                SELECT
                    User_ID,
                    Name,
                    Email
                FROM `user`
                WHERE Email = %s
                AND Password = %s
            """

            cursor.execute(
                query,
                (username, password)
            )

            result = cursor.fetchone()

            if result:

                user_id = result[0]
                user_name = result[1]

                messagebox.showinfo(
                    "Login Successful",
                    f"Welcome {user_name}!",
                    parent=app
                )

                # =================================================
                # CHECK LATEST BOOKING
                # =================================================

                cursor.execute(
                    """
                    SELECT
                        b.Booking_ID,
                        b.Booking_Status,
                        p.Payment_Status,
                        p.Admin_Status
                    FROM booking b
                    LEFT JOIN payment p
                        ON b.Booking_ID = p.Booking_ID
                    WHERE b.User_ID = %s
                    ORDER BY b.Booking_ID DESC
                    LIMIT 1
                    """,
                    (user_id,)
                )

                booking_result = cursor.fetchone()

                # =================================================
                # NO BOOKING
                # =================================================

                if not booking_result:

                    travel_page(
                        user_id,
                        app
                    )

                else:

                    booking_id = booking_result[0]
                    booking_status = booking_result[1]
                    payment_status = booking_result[2]
                    admin_status = booking_result[3]

                    # =================================================
                    # CANCELLED BOOKING
                    # =================================================
                    #
                    # If the latest booking was cancelled,
                    # allow the user to make a new booking.
                    #
                    # =================================================

                    if (
                        booking_status == "Cancelled"
                        or admin_status in ("Cancelled", "Rejected")
                    ):

                        if admin_status == "Rejected":

                            messagebox.showinfo(
                                "Booking Rejected",
                                "Your previous booking was rejected "
                                "by the admin.\n\n"
                                "You can make a new booking.",
                                parent=app
                            )

                        else:

                            messagebox.showinfo(
                                "Booking Cancelled",
                                "Your previous booking was cancelled.\n\n"
                                "You can make a new booking.",
                                parent=app
                            )

                        travel_page(
                            user_id,
                            app
                        )

                    # =================================================
                    # PAYMENT COMPLETED
                    # =================================================

                    elif payment_status == "Paid":

                        payment_confirmation_page(
                            user_id,
                            app
                        )

                    # =================================================
                    # PAYMENT NOT COMPLETED
                    # =================================================

                    else:

                        travel_page(
                            user_id,
                            app
                        )

            else:

                messagebox.showerror(
                    "Login Failed",
                    "Invalid User email or password.",
                    parent=app
                )

    except Exception as error:

        messagebox.showerror(
            "Database Error",
            f"Could not process login.\n\n{error}",
            parent=app
        )

    finally:

        if cursor:
            cursor.close()

        if connection:
            connection.close()


# =========================================================
# LOGIN TYPE CHANGE
# =========================================================

def login_type_changed(choice):

    if choice == "User":

        register_button.pack(
            side="left",
            padx=10
        )

    else:

        register_button.pack_forget()


# =========================================================
# MAIN WINDOW
# =========================================================

theme.apply_theme()

app = ctk.CTk()

app.title("Trip Management System")
app.state("zoomed")
app.resizable(True, True)


# =========================================================
# HEADER BANNER
# =========================================================

header_frame = ctk.CTkFrame(
    app,
    height=210,
    corner_radius=0,
    border_width=0,
    fg_color=theme.PRIMARY
)

header_frame.pack(
    fill="x"
)

header_frame.pack_propagate(False)

title_label = ctk.CTkLabel(
    header_frame,
    text="TRIP MANAGEMENT SYSTEM",
    font=(theme.FONT, 34, "bold"),
    text_color="#FFFFFF"
)

title_label.pack(
    pady=(55, 6)
)

tagline_label = ctk.CTkLabel(
    header_frame,
    text="Plan  \u2022  Book  \u2022  Travel",
    font=(theme.FONT, 16),
    text_color="#CFFAFE"
)

tagline_label.pack()


# =========================================================
# LOGIN CARD
# =========================================================

login_card = ctk.CTkFrame(
    app,
    width=440,
    corner_radius=18
)

login_card.pack(
    pady=(25, 0),
    ipadx=30,
    ipady=10
)

welcome_label = ctk.CTkLabel(
    login_card,
    text="Welcome Back",
    font=(theme.FONT, 24, "bold"),
    text_color=theme.PRIMARY_DARK
)

welcome_label.pack(
    pady=(28, 2)
)

welcome_sub_label = ctk.CTkLabel(
    login_card,
    text="Sign in to continue",
    font=(theme.FONT, 13),
    text_color=theme.MUTED
)

welcome_sub_label.pack(
    pady=(0, 14)
)


# =========================================================
# LOGIN TYPE
# =========================================================

login_type_box = ctk.CTkComboBox(
    login_card,
    values=[
        "Admin",
        "User"
    ],
    width=320,
    height=42,
    command=login_type_changed
)

login_type_box.set("Select Login Type")

login_type_box.pack(
    pady=10
)


# =========================================================
# USERNAME / EMAIL
# =========================================================

username_entry = ctk.CTkEntry(
    login_card,
    placeholder_text="Username / Email",
    width=320,
    height=42
)

username_entry.pack(
    pady=10
)


# =========================================================
# PASSWORD
# =========================================================

login_password_entry = ctk.CTkEntry(
    login_card,
    placeholder_text="Password",
    show="*",
    width=320,
    height=42
)

login_password_entry.pack(
    pady=10
)


# =========================================================
# BUTTON FRAME
# =========================================================

button_frame = ctk.CTkFrame(
    login_card,
    fg_color="transparent",
    border_width=0
)

button_frame.pack(
    pady=(18, 28)
)


# =========================================================
# LOGIN BUTTON
# =========================================================

login_button = ctk.CTkButton(
    button_frame,
    text="LOGIN",
    width=150,
    height=42,
    font=(theme.FONT, 14, "bold"),
    command=login
)

login_button.pack(
    side="left",
    padx=10
)


# =========================================================
# REGISTER BUTTON
# =========================================================

register_button = ctk.CTkButton(
    button_frame,
    text="REGISTER",
    width=150,
    height=42,
    font=(theme.FONT, 14, "bold"),
    fg_color=theme.ACCENT,
    hover_color="#EA580C",
    command=register_page
)

register_button.pack_forget()


# =========================================================
# START APPLICATION
# =========================================================

app.mainloop()      