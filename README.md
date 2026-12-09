# 🧳 Trip Management System

A desktop application for planning and booking complete trips, built as an **Advanced Database Management Systems (ADBMS)** project. Users register, book travel, add stays, food and tourist places, and pay. An admin reviews and confirms payments. All data is stored in a **MySQL** database.

![Python](https://img.shields.io/badge/Python-3.12-blue)
![MySQL](https://img.shields.io/badge/Database-MySQL-orange)
![UI](https://img.shields.io/badge/UI-CustomTkinter-teal)

---

## ✨ Features

### For users
- **Registration & login** with input validation (age, phone, duplicate checks)
- **Travel booking**: choose country → state → city for origin and destination, one-way or round trip
- **Smart transport options**: only sensible vehicles are offered for a route (e.g. international trips = aeroplane; land-border trips between USA and Canada also allow train, bus, car)
- **Distance-based pricing**: transport cost is computed from the real distance between cities, so the price shown is the price charged
- **Stay, Food and Tourist Place** steps, each with cost calculation and a **Skip** option
- **Date rules**: stay, food and visit dates must fall inside the trip dates; custom calendar **date picker**
- **Payment** via UPI (QR code), Debit Card or Credit Card, with a demo PIN check
- **Payment confirmation & cancellation** page

### For admins
- **Admin dashboard** listing users and their booking history
- **Confirm or reject payments**; a receipt is generated on confirmation

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|------------|
| Language | Python 3 |
| GUI | CustomTkinter, Tkinter (`ttk.Treeview`) |
| Database | MySQL (`mysql-connector-python`) |
| Images | Pillow |

---

## 📁 Project Structure

```
ADBMS_Project/
├── main.py                  # Entry point: registration, login (user / admin)
├── database.py              # MySQL connection helper
├── travel.py                # Travel booking page
├── stay.py                  # Hotel / stay page
├── food.py                  # Food selection page
├── tourist_place.py         # Tourist places page
├── payment.py               # Payment page (UPI / card)
├── payment_confirmation.py  # Confirmation, receipt view, cancellation
├── admin_dashboard.py       # Admin panel
├── pricing.py               # Cities, distances, transport rules and prices (INR)
├── trip_rules.py            # Trip date validation and skip logic
├── date_picker.py           # Reusable calendar widget
├── theme.py                 # UI colours, fonts, table styling
├── trip_theme.json          # CustomTkinter theme
├── images/upi_qr.png        # UPI QR code shown at payment
├── requirements.txt
└── README.md
```

---

## 🗄️ Database

The app connects to a MySQL database named **`trip_management`**. Tables used by the code:

| Table | Purpose |
|-------|---------|
| `user` | Registered users |
| `admin` | Admin credentials |
| `country`, `state`, `city` | Location hierarchy |
| `booking` | Travel booking (origin, destination, dates, transport mode) |
| `stay` | Hotel details and room count per booking |
| `food` | Meal choice per booking |
| `tourist_place` | Places to visit per booking |
| `payment` | Payment mode and status |
| `receipt` | Receipt issued when admin confirms payment |

> 📌 Add your SQL schema file (e.g. `schema.sql`) to the repository so others can recreate the database.

---

## 🚀 Getting Started

### Prerequisites
- Python 3.10+
- MySQL Server running locally

### Setup

```bash
# 1. Clone the repository
git clone https://github.com/<your-username>/<your-repo>.git
cd <your-repo>

# 2. (Optional) create a virtual environment
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # macOS / Linux

# 3. Install dependencies
pip install -r requirements.txt

# 4. Create the database and tables in MySQL
#    (import your schema.sql into a database named: trip_management)

# 5. Set your MySQL credentials in database.py

# 6. Run the app
python main.py
```

---

## 🔄 Application Flow

```
Register / Login
      │
      ├── Admin ──► Dashboard ──► Confirm / Reject payments ──► Receipt
      │
      └── User ──► Travel ──► Stay ──► Food ──► Tourist Place ──► Payment ──► Confirmation
```

---

## 🔮 Future Improvements
- Hash passwords instead of storing them as plain text
- Load database credentials from environment variables
- Add more cities and countries
- Export receipts as PDF

---

## 👤 Author

**Your Name**
GitHub: [@your-username](https://github.com/your-username)

## 📄 License

This project was created for educational purposes.
