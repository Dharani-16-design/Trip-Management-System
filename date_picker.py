"""
Calendar date picker used on the Travel, Stay and Tourist Place pages.

    picker = DatePicker(parent, placeholder="Travel Date",
                        min_date=lambda: date.today(), command=on_change)
    picker.get()  -> "DD-MM-YYYY"  (or "" when nothing is selected)
    picker.set("25-12-2026")  /  picker.set("")  to clear

It behaves like the old text boxes (get / insert / delete) so the rest of
the page code did not have to change.
"""

import calendar
from datetime import date, datetime

import customtkinter as ctk
import theme

MONTHS = [
    "January", "February", "March", "April", "May", "June",
    "July", "August", "September", "October", "November", "December"
]


def _as_date(value):
    if value is None:
        return None
    if isinstance(value, datetime):
        return value.date()
    if isinstance(value, date):
        return value
    return None


class DatePicker(ctk.CTkFrame):

    def __init__(
        self,
        master,
        placeholder="Select date",
        width=380,
        height=40,
        min_date=None,
        max_date=None,
        command=None
    ):

        super().__init__(
            master,
            fg_color="transparent",
            border_width=0,
            width=width,
            height=height
        )

        self._dp_placeholder = placeholder
        self._dp_value = None
        self._dp_min = min_date
        self._dp_max = max_date
        self._dp_command = command
        self._dp_popup = None
        self._dp_year = date.today().year
        self._dp_month = date.today().month

        self._dp_button = ctk.CTkButton(
            self,
            text=placeholder,
            width=width - 50,
            height=height,
            anchor="w",
            font=(theme.FONT, 13),
            fg_color="#F8FAFC",
            hover_color="#E0F2F7",
            text_color=theme.MUTED,
            border_width=1,
            border_color="#CBD5E1",
            command=self.open
        )

        self._dp_button.pack(side="left")

        self._dp_icon = ctk.CTkButton(
            self,
            text="\U0001F4C5",
            width=44,
            height=height,
            font=(theme.FONT, 16),
            command=self.open
        )

        self._dp_icon.pack(side="left", padx=(6, 0))

    # -----------------------------------------------------
    # TEXT-BOX STYLE API
    # -----------------------------------------------------

    def get(self):

        if self._dp_value is None:
            return ""

        return self._dp_value.strftime("%d-%m-%Y")

    def set(self, value):

        parsed = None

        if isinstance(value, str):

            text = value.strip()

            if text:
                try:
                    parsed = datetime.strptime(text, "%d-%m-%Y").date()
                except ValueError:
                    parsed = None

        else:
            parsed = _as_date(value)

        self._dp_value = parsed

        if parsed is None:

            self._dp_button.configure(
                text=self._dp_placeholder,
                text_color=theme.MUTED
            )

        else:

            self._dp_year = parsed.year
            self._dp_month = parsed.month

            self._dp_button.configure(
                text=parsed.strftime("%d-%m-%Y"),
                text_color=theme.TEXT
            )

    def insert(self, index, text):
        self.set(text)

    def delete(self, first=0, last=None):
        self.set("")

    # -----------------------------------------------------
    # LIMITS
    # -----------------------------------------------------

    def _limit(self, limit):

        if callable(limit):
            try:
                limit = limit()
            except Exception:
                limit = None

        return _as_date(limit)

    # -----------------------------------------------------
    # POPUP
    # -----------------------------------------------------

    def open(self):

        if self._dp_popup is not None:
            try:
                self._dp_popup.lift()
                return
            except Exception:
                self._dp_popup = None

        start = self._dp_value

        if start is None:

            start = date.today()

            low = self._limit(self._dp_min)
            high = self._limit(self._dp_max)

            if low and start < low:
                start = low

            if high and start > high:
                start = high

        self._dp_year = start.year
        self._dp_month = start.month

        popup = ctk.CTkToplevel(self)

        self._dp_popup = popup

        popup.title("Select Date")
        popup.resizable(False, False)

        try:
            popup.transient(self.winfo_toplevel())
            x = self.winfo_rootx()
            y = self.winfo_rooty() + self.winfo_height() + 4
            popup.geometry(f"+{x}+{y}")
        except Exception:
            pass

        popup.protocol("WM_DELETE_WINDOW", self._close)

        self._dp_body = ctk.CTkFrame(
            popup,
            corner_radius=12
        )

        self._dp_body.pack(
            padx=10,
            pady=10
        )

        self._render()

        popup.after(150, self._grab)

    def _grab(self):

        try:
            self._dp_popup.grab_set()
        except Exception:
            pass

    def _close(self):

        popup = self._dp_popup
        self._dp_popup = None

        if popup is not None:

            try:
                popup.grab_release()
            except Exception:
                pass

            try:
                popup.destroy()
            except Exception:
                pass

    def _shift_month(self, step):

        month = self._dp_month + step
        year = self._dp_year

        while month < 1:
            month += 12
            year -= 1

        while month > 12:
            month -= 12
            year += 1

        self._dp_month = month
        self._dp_year = year

        self._render()

    def _shift_year(self, step):

        self._dp_year += step

        self._render()

    def _pick(self, chosen):

        self.set(chosen)

        self._close()

        if self._dp_command:
            self._dp_command()

    def _render(self):

        body = self._dp_body

        for child in body.winfo_children():
            child.destroy()

        low = self._limit(self._dp_min)
        high = self._limit(self._dp_max)
        today = date.today()

        # ---------------- header ----------------

        header = ctk.CTkFrame(
            body,
            fg_color="transparent",
            border_width=0
        )

        header.pack(
            padx=10,
            pady=(10, 4)
        )

        for text, action in (
            ("\u00AB", lambda: self._shift_year(-1)),
            ("\u2039", lambda: self._shift_month(-1))
        ):
            ctk.CTkButton(
                header,
                text=text,
                width=34,
                height=30,
                command=action
            ).pack(side="left", padx=2)

        ctk.CTkLabel(
            header,
            text=f"{MONTHS[self._dp_month - 1]} {self._dp_year}",
            width=140,
            font=(theme.FONT, 15, "bold"),
            text_color=theme.PRIMARY_DARK
        ).pack(side="left", padx=4)

        for text, action in (
            ("\u203A", lambda: self._shift_month(1)),
            ("\u00BB", lambda: self._shift_year(1))
        ):
            ctk.CTkButton(
                header,
                text=text,
                width=34,
                height=30,
                command=action
            ).pack(side="left", padx=2)

        # ---------------- day grid ----------------

        grid = ctk.CTkFrame(
            body,
            fg_color="transparent",
            border_width=0
        )

        grid.pack(
            padx=10,
            pady=4
        )

        for column, name in enumerate(
            ("Mo", "Tu", "We", "Th", "Fr", "Sa", "Su")
        ):
            ctk.CTkLabel(
                grid,
                text=name,
                width=38,
                font=(theme.FONT, 12, "bold"),
                text_color=theme.MUTED
            ).grid(row=0, column=column, padx=1, pady=2)

        weeks = calendar.Calendar(firstweekday=0).monthdayscalendar(
            self._dp_year,
            self._dp_month
        )

        for row, week in enumerate(weeks, start=1):

            for column, day in enumerate(week):

                if day == 0:
                    continue

                current = date(
                    self._dp_year,
                    self._dp_month,
                    day
                )

                allowed = True

                if low and current < low:
                    allowed = False

                if high and current > high:
                    allowed = False

                selected = (current == self._dp_value)

                if selected:
                    fg = theme.PRIMARY
                    txt = "#FFFFFF"
                elif current == today:
                    fg = theme.PRIMARY_LIGHT
                    txt = theme.PRIMARY_DARK
                else:
                    fg = "transparent"
                    txt = theme.TEXT

                ctk.CTkButton(
                    grid,
                    text=str(day),
                    width=38,
                    height=32,
                    corner_radius=8,
                    fg_color=fg,
                    text_color=txt,
                    text_color_disabled="#CBD5E1",
                    hover_color=theme.PRIMARY_LIGHT,
                    state="normal" if allowed else "disabled",
                    command=lambda d=current: self._pick(d)
                ).grid(row=row, column=column, padx=1, pady=1)

        # ---------------- footer ----------------

        footer = ctk.CTkFrame(
            body,
            fg_color="transparent",
            border_width=0
        )

        footer.pack(
            padx=10,
            pady=(4, 10)
        )

        today_ok = not (
            (low and today < low) or (high and today > high)
        )

        ctk.CTkButton(
            footer,
            text="Today",
            width=90,
            height=30,
            state="normal" if today_ok else "disabled",
            command=lambda: self._pick(today)
        ).pack(side="left", padx=4)

        ctk.CTkButton(
            footer,
            text="Clear",
            width=90,
            height=30,
            fg_color=theme.NEUTRAL,
            hover_color=theme.NEUTRAL_HOVER,
            command=lambda: self._pick(None)
        ).pack(side="left", padx=4)

        ctk.CTkButton(
            footer,
            text="Close",
            width=90,
            height=30,
            fg_color=theme.NEUTRAL,
            hover_color=theme.NEUTRAL_HOVER,
            command=self._close
        ).pack(side="left", padx=4)
