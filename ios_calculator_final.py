# ios_calculator_final.py
import re
import customtkinter as ctk
from tkinter import messagebox

# Appearance
ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

# === SCALING ADJUSTED FOR WINDOWS 125–150% DPI ===
ctk.set_widget_scaling(0.80)
ctk.set_window_scaling(0.85)

# Colors & Fonts
IOS_ORANGE = "#ff9500"
IOS_LIGHT_GRAY = "#f2f2f7"
IOS_DARK_GRAY = "#1c1c1e"
DIGIT_BG = "#4b4b4d"
CLEAR_BG = "#d4d4d2"
BUTTON_FONT = ("Segoe UI", 20, "bold")

_ALLOWED = re.compile(r'^[0-9\.\+\-\*/%\(\)\s]+$')

class Calculator(ctk.CTk):
    def __init__(self):
        super().__init__()

        # Wider window so right column is never clipped
        self.geometry("380x580")
        self.title("iOS Calculator")
        self.resizable(False, False)

        self.expr = ctk.StringVar(value="")
        self.output = ctk.StringVar(value="0")

        self._display()
        self._buttons()

    # ---------------------------------------------------
    def _display(self):
        frame = ctk.CTkFrame(self, fg_color=IOS_LIGHT_GRAY, corner_radius=18)
        frame.pack(fill="x", padx=14, pady=14)

        ctk.CTkLabel(
            frame, textvariable=self.expr,
            font=("Segoe UI", 16), text_color="#8e8e93", anchor="e"
        ).pack(fill="x", padx=10, pady=(8,0))

        ctk.CTkLabel(
            frame, textvariable=self.output,
            font=("Segoe UI", 44, "bold"),
            text_color=IOS_DARK_GRAY, anchor="e"
        ).pack(fill="x", padx=10, pady=(0,12))

    # ---------------------------------------------------
    def _buttons(self):
        frame = ctk.CTkFrame(self, fg_color="transparent")
        frame.pack(expand=True, fill="both", padx=10)

        layout = [
            ["AC", "±", "%", "/"],
            ["7", "8", "9", "*"],
            ["4", "5", "6", "-"],
            ["1", "2", "3", "+"],
            ["0", ".", "="],
        ]

        # button width decrease fixes clipping
        BW = 65        # button width
        BH = 65        # height
        BW_ZERO = 140  # wide zero button

        # grid setup: always 4 columns
        for r in range(5):
            frame.grid_rowconfigure(r, weight=1)
        for c in range(4):
            frame.grid_columnconfigure(c, weight=1)

        # Create buttons
        for r, row in enumerate(layout):
            # Normal rows
            if r < 4:
                for c, key in enumerate(row):
                    self._make_btn(frame, key, r, c, BW, BH)
            else:
                # last row: 0 wide + . + =
                self._make_btn(frame, "0", r, 0, BW_ZERO, BH, colspan=2)
                self._make_btn(frame, ".", r, 2, BW, BH)
                self._make_btn(frame, "=", r, 3, BW, BH)

    # ---------------------------------------------------
    def _make_btn(self, parent, key, r, c, w, h, colspan=1):

        if key in ["/", "*", "-", "+", "="]:
            fg = IOS_ORANGE
            txt = "÷" if key == "/" else "×" if key == "*" else key
            tc = "white"
        elif key == "AC":
            fg = CLEAR_BG
            txt = key
            tc = "black"
        elif key in ["±", "%"]:
            fg = "#cccccc"
            txt = key
            tc = "black"
        else:
            fg = DIGIT_BG
            txt = key
            tc = "white"

        btn = ctk.CTkButton(
            parent,
            text=txt,
            fg_color=fg,
            text_color=tc,
            width=w,
            height=h,
            corner_radius=32,
            font=BUTTON_FONT
        )

        # commands
        if key == "AC":
            btn.configure(command=self._clear)
        elif key == "=":
            btn.configure(command=self._calc)
        elif key in ["+", "-", "*", "/"]:
            btn.configure(command=lambda k=key: self._op(k))
        elif key == ".":
            btn.configure(command=lambda: self._add("."))
        elif key == "±":
            btn.configure(command=self._negate)
        elif key == "%":
            btn.configure(command=self._percent)
        else:
            btn.configure(command=lambda k=key: self._add(k))

        btn.grid(row=r, column=c, padx=6, pady=8, sticky="nsew", columnspan=colspan)

    # ---------------------------------------------------
    # Logic
    def _add(self, ch):
        e = self.expr.get()
        if e == "0" and ch != ".":
            e = ""
        self.expr.set(e + ch)

    def _op(self, op):
        e = self.expr.get()
        if not e:
            if op == "-":
                self.expr.set("-")
            return
        if e[-1] in "+-*/":
            e = e[:-1]
        self.expr.set(e + op)

    def _clear(self):
        self.expr.set("")
        self.output.set("0")

    def _calc(self):
        e = self.expr.get()
        if not e:
            return
        if not _ALLOWED.match(e):
            messagebox.showerror("Error", "Invalid expression")
            return

        try:
            r = eval(e, {"__builtins__": None}, {})
            if isinstance(r, float) and r.is_integer():
                r = int(r)
            self.output.set(str(r))
            self.expr.set(str(r))
        except:
            messagebox.showerror("Error", "Calculation failed")

    def _negate(self):
        e = self.expr.get()
        if e.startswith("-"):
            self.expr.set(e[1:])
        else:
            self.expr.set("-" + e)

    def _percent(self):
        e = self.expr.get()
        try:
            self.expr.set(str(float(e) / 100.0))
        except:
            pass


if __name__ == "__main__":
    Calculator().mainloop()
