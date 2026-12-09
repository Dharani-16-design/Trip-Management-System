"""
Small helpers shared by the Stay, Food and Tourist Place pages.
They only validate dates and clear a skipped section; no table is changed.
"""

from datetime import datetime, timedelta
from tkinter import messagebox

from database import connect_database

# If the trip has no return date, a stay / visit may be at most
# this many days after the travel date.
MAX_DAYS_WITHOUT_RETURN = 90

_SECTION_TABLES = ("stay", "food", "tourist_place")


def _to_datetime(value):
    """MySQL gives a date; accept datetime / 'YYYY-MM-DD' text too."""

    if isinstance(value, datetime):
        return datetime(value.year, value.month, value.day)

    if hasattr(value, "year"):
        return datetime(value.year, value.month, value.day)

    return datetime.strptime(str(value)[:10], "%Y-%m-%d")


def get_trip_info(booking_id):
    """
    Facts about the saved booking that the Stay / Food / Place pages need.
    Returns a dict or None.
    """

    connection = None
    cursor = None

    try:

        connection = connect_database()
        cursor = connection.cursor()

        cursor.execute(
            """
            SELECT
                b.Travel_Date,
                b.Return_Date,
                b.Transport_Mode,
                oc.City_Name,
                dc.City_Name,
                (
                    SELECT COUNT(*)
                    FROM stay s
                    WHERE s.Booking_ID = b.Booking_ID
                )
            FROM booking b
            INNER JOIN city oc
                ON b.Origin_City_ID = oc.City_ID
            INNER JOIN city dc
                ON b.Destination_City_ID = dc.City_ID
            WHERE b.Booking_ID = %s
            """,
            (booking_id,)
        )

        row = cursor.fetchone()

    except Exception:

        return None

    finally:

        if cursor:
            cursor.close()

        if connection:
            connection.close()

    if not row or row[0] is None:
        return None

    return {
        "travel": _to_datetime(row[0]),
        "return": _to_datetime(row[1]) if row[1] is not None else None,
        "mode": row[2],
        "origin": row[3],
        "destination": row[4],
        "has_stay": bool(row[5])
    }


def trip_window(booking_id):
    """
    (first_day, last_day, last_text) allowed for stay / food / visit
    dates, or None when the booking cannot be read.
    """

    info = get_trip_info(booking_id)

    if info is None:
        return None

    if info["return"] is not None:

        return (info["travel"], info["return"], "return date")

    return (
        info["travel"],
        info["travel"] + timedelta(days=MAX_DAYS_WITHOUT_RETURN),
        f"{MAX_DAYS_WITHOUT_RETURN} days after the travel date"
    )


def check_inside_trip(booking_id, start_date, end_date):
    """
    Returns None when start_date..end_date is inside the trip dates
    saved for this booking, otherwise a message explaining the problem.
    """

    window = trip_window(booking_id)

    if window is None:
        return None

    travel, last_day, last_text = window

    if start_date < travel:

        return (
            "This date is before your travel date "
            f"({travel.strftime('%d-%m-%Y')})."
        )

    if end_date > last_day:

        return (
            "This date is after your "
            f"{last_text} ({last_day.strftime('%d-%m-%Y')})."
        )

    return None


def clear_section(booking_id, table, parent):
    """
    Used by SKIP: removes anything already saved in `table`
    for this booking so it is not charged. Returns True on success.
    """

    if table not in _SECTION_TABLES:
        return False

    connection = None
    cursor = None

    try:

        connection = connect_database()
        cursor = connection.cursor()

        cursor.execute(
            f"DELETE FROM {table} WHERE Booking_ID = %s",
            (booking_id,)
        )

        connection.commit()

        return True

    except Exception as error:

        if connection:
            connection.rollback()

        messagebox.showerror(
            "Database Error",
            f"Could not skip this step.\n\n{error}",
            parent=parent
        )

        return False

    finally:

        if cursor:
            cursor.close()

        if connection:
            connection.close()
