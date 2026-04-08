import tkinter as tk
from tkinter import font
import math
import re

# ─── Palette colori ───────────────────────────────────────────────────────────
BG          = "#1e1e2e"
DISPLAY_BG  = "#11111b"
DISPLAY_FG  = "#cdd6f4"
HIST_FG     = "#6c7086"

BTN_NUM     = "#313244"
BTN_NUM_FG  = "#cdd6f4"

BTN_OP      = "#45475a"
BTN_OP_FG   = "#89b4fa"

BTN_SCI     = "#1e1e2e"
BTN_SCI_FG  = "#a6e3a1"

BTN_ACT     = "#89b4fa"
BTN_ACT_FG  = "#1e1e2e"

BTN_EQ      = "#a6e3a1"
BTN_EQ_FG   = "#1e1e2e"

BTN_CLR     = "#f38ba8"
BTN_CLR_FG  = "#1e1e2e"

BTN_HOVER_DARK  = "#585b70"
BTN_HOVER_LIGHT = "#b4befe"

FONT_DISPLAY = ("Consolas", 28, "bold")
FONT_HIST    = ("Consolas", 11)
FONT_BTN_LG  = ("Consolas", 14, "bold")
FONT_BTN_SM  = ("Consolas", 11)


class Calcolatrice(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Calcolatrice Scientifica")
        self.resizable(False, False)
        self.configure(bg=BG)

        self.expr        = ""
        self.history_str = ""
        self.mem         = 0.0
        self.new_num     = False      # dopo = inizia nuova espressione
        self.deg_mode    = True       # True=gradi, False=radianti

        self._build_ui()
        self._bind_keys()

    # ── Costruzione UI ────────────────────────────────────────────────────────

    def _build_ui(self):
        pad = dict(padx=6, pady=6)

        # Display
        disp_frame = tk.Frame(self, bg=DISPLAY_BG, bd=0)
        disp_frame.pack(fill="x", padx=10, pady=(10, 0))

        self.lbl_hist = tk.Label(disp_frame, text="", anchor="e",
                                 bg=DISPLAY_BG, fg=HIST_FG, font=FONT_HIST,
                                 height=2, wraplength=420, justify="right")
        self.lbl_hist.pack(fill="x", padx=10, pady=(8, 0))

        self.lbl_expr = tk.Label(disp_frame, text="0", anchor="e",
                                 bg=DISPLAY_BG, fg=DISPLAY_FG,
                                 font=FONT_DISPLAY, height=2)
        self.lbl_expr.pack(fill="x", padx=10, pady=(0, 8))

        # Indicatore DEG/RAD + MEM
        info_frame = tk.Frame(self, bg=BG)
        info_frame.pack(fill="x", padx=10)

        self.lbl_mode = tk.Label(info_frame, text="DEG", bg=BG,
                                 fg=BTN_ACT, font=("Consolas", 10, "bold"))
        self.lbl_mode.pack(side="left", padx=6)

        self.lbl_mem = tk.Label(info_frame, text="", bg=BG,
                                fg=BTN_EQ, font=("Consolas", 10, "bold"))
        self.lbl_mem.pack(side="left", padx=6)

        # Griglia pulsanti
        btn_frame = tk.Frame(self, bg=BG)
        btn_frame.pack(padx=10, pady=10)

        # layout: (testo, riga, col, colspan, bg, fg, font_key)
        layout = [
            # riga 0 – funzioni scientifiche avanzate
            ("sin",   0, 0, 1, BTN_SCI, BTN_SCI_FG, "sm"),
            ("cos",   0, 1, 1, BTN_SCI, BTN_SCI_FG, "sm"),
            ("tan",   0, 2, 1, BTN_SCI, BTN_SCI_FG, "sm"),
            ("sinh",  0, 3, 1, BTN_SCI, BTN_SCI_FG, "sm"),
            ("cosh",  0, 4, 1, BTN_SCI, BTN_SCI_FG, "sm"),
            ("tanh",  0, 5, 1, BTN_SCI, BTN_SCI_FG, "sm"),

            # riga 1
            ("asin",  1, 0, 1, BTN_SCI, BTN_SCI_FG, "sm"),
            ("acos",  1, 1, 1, BTN_SCI, BTN_SCI_FG, "sm"),
            ("atan",  1, 2, 1, BTN_SCI, BTN_SCI_FG, "sm"),
            ("log",   1, 3, 1, BTN_SCI, BTN_SCI_FG, "sm"),
            ("ln",    1, 4, 1, BTN_SCI, BTN_SCI_FG, "sm"),
            ("√",     1, 5, 1, BTN_SCI, BTN_SCI_FG, "sm"),

            # riga 2
            ("xʸ",    2, 0, 1, BTN_SCI, BTN_SCI_FG, "sm"),
            ("x²",    2, 1, 1, BTN_SCI, BTN_SCI_FG, "sm"),
            ("x³",    2, 2, 1, BTN_SCI, BTN_SCI_FG, "sm"),
            ("1/x",   2, 3, 1, BTN_SCI, BTN_SCI_FG, "sm"),
            ("n!",    2, 4, 1, BTN_SCI, BTN_SCI_FG, "sm"),
            ("π",     2, 5, 1, BTN_SCI, BTN_SCI_FG, "sm"),

            # riga 3
            ("MC",    3, 0, 1, BTN_OP, BTN_OP_FG, "sm"),
            ("MR",    3, 1, 1, BTN_OP, BTN_OP_FG, "sm"),
            ("M+",    3, 2, 1, BTN_OP, BTN_OP_FG, "sm"),
            ("M-",    3, 3, 1, BTN_OP, BTN_OP_FG, "sm"),
            ("e",     3, 4, 1, BTN_SCI, BTN_SCI_FG, "sm"),
            ("DEG",   3, 5, 1, BTN_ACT, BTN_ACT_FG, "sm"),

            # riga 4
            ("AC",    4, 0, 1, BTN_CLR, BTN_CLR_FG, "lg"),
            ("⌫",     4, 1, 1, BTN_CLR, BTN_CLR_FG, "lg"),
            ("(",     4, 2, 1, BTN_OP,  BTN_OP_FG,  "lg"),
            (")",     4, 3, 1, BTN_OP,  BTN_OP_FG,  "lg"),
            ("%",     4, 4, 1, BTN_OP,  BTN_OP_FG,  "lg"),
            ("÷",     4, 5, 1, BTN_OP,  BTN_OP_FG,  "lg"),

            # riga 5
            ("7",     5, 0, 1, BTN_NUM, BTN_NUM_FG, "lg"),
            ("8",     5, 1, 1, BTN_NUM, BTN_NUM_FG, "lg"),
            ("9",     5, 2, 1, BTN_NUM, BTN_NUM_FG, "lg"),
            ("×",     5, 3, 1, BTN_OP,  BTN_OP_FG,  "lg"),
            ("EXP",   5, 4, 1, BTN_SCI, BTN_SCI_FG, "sm"),
            ("±",     5, 5, 1, BTN_OP,  BTN_OP_FG,  "lg"),

            # riga 6
            ("4",     6, 0, 1, BTN_NUM, BTN_NUM_FG, "lg"),
            ("5",     6, 1, 1, BTN_NUM, BTN_NUM_FG, "lg"),
            ("6",     6, 2, 1, BTN_NUM, BTN_NUM_FG, "lg"),
            ("-",     6, 3, 1, BTN_OP,  BTN_OP_FG,  "lg"),
            ("10ˣ",   6, 4, 1, BTN_SCI, BTN_SCI_FG, "sm"),
            ("eˣ",    6, 5, 1, BTN_SCI, BTN_SCI_FG, "sm"),

            # riga 7
            ("1",     7, 0, 1, BTN_NUM, BTN_NUM_FG, "lg"),
            ("2",     7, 1, 1, BTN_NUM, BTN_NUM_FG, "lg"),
            ("3",     7, 2, 1, BTN_NUM, BTN_NUM_FG, "lg"),
            ("+",     7, 3, 1, BTN_OP,  BTN_OP_FG,  "lg"),
            ("|x|",   7, 4, 1, BTN_SCI, BTN_SCI_FG, "sm"),
            ("∛",     7, 5, 1, BTN_SCI, BTN_SCI_FG, "sm"),

            # riga 8
            ("0",     8, 0, 2, BTN_NUM, BTN_NUM_FG, "lg"),
            (".",     8, 2, 1, BTN_NUM, BTN_NUM_FG, "lg"),
            ("=",     8, 3, 3, BTN_EQ,  BTN_EQ_FG,  "lg"),
        ]

        self.buttons = {}
        for item in layout:
            txt, r, c, cs, bg, fg, fk = item
            f = FONT_BTN_LG if fk == "lg" else FONT_BTN_SM
            b = tk.Button(
                btn_frame, text=txt,
                bg=bg, fg=fg, font=f,
                activebackground=BTN_HOVER_DARK, activeforeground=fg,
                relief="flat", bd=0, cursor="hand2",
                width=4, height=2,
                command=lambda t=txt: self._on_btn(t)
            )
            b.grid(row=r, column=c, columnspan=cs,
                   padx=3, pady=3, sticky="nsew")
            self._add_hover(b, bg)
            self.buttons[txt] = b

        for i in range(6):
            btn_frame.columnconfigure(i, weight=1)
        for i in range(9):
            btn_frame.rowconfigure(i, weight=1)

    def _add_hover(self, btn, original_bg):
        lighter = BTN_HOVER_LIGHT if original_bg in (BTN_EQ, BTN_ACT) else BTN_HOVER_DARK
        btn.bind("<Enter>", lambda e: btn.config(bg=lighter))
        btn.bind("<Leave>", lambda e: btn.config(bg=original_bg))

    def _bind_keys(self):
        keys = {
            "0":"0","1":"1","2":"2","3":"3","4":"4",
            "5":"5","6":"6","7":"7","8":"8","9":"9",
            ".":".", "+":"+", "-":"-", "*":"×", "/":"÷",
            "(":"(", ")":")", "%":"%",
            "<Return>":"=", "<KP_Enter>":"=",
            "<BackSpace>":"⌫", "<Escape>":"AC",
        }
        for key, action in keys.items():
            self.bind(key, lambda e, a=action: self._on_btn(a))

    # ── Logica pulsanti ───────────────────────────────────────────────────────

    def _on_btn(self, t):
        if t in "0123456789":
            self._append_num(t)
        elif t == ".":
            self._append_dot()
        elif t in ("+", "-", "×", "÷", "%", "(", ")"):
            self._append_op(t)
        elif t == "=":
            self._calc()
        elif t == "AC":
            self._reset()
        elif t == "⌫":
            self._backspace()
        elif t == "±":
            self._negate()
        elif t == "π":
            self._insert_const(str(math.pi))
        elif t == "e":
            self._insert_const(str(math.e))
        elif t == "EXP":
            self._append_raw("e+")
        elif t == "DEG":
            self._toggle_deg()
        # funzioni unarie
        elif t == "sin":   self._wrap_func("sin")
        elif t == "cos":   self._wrap_func("cos")
        elif t == "tan":   self._wrap_func("tan")
        elif t == "sinh":  self._wrap_func("sinh")
        elif t == "cosh":  self._wrap_func("cosh")
        elif t == "tanh":  self._wrap_func("tanh")
        elif t == "asin":  self._wrap_func("asin")
        elif t == "acos":  self._wrap_func("acos")
        elif t == "atan":  self._wrap_func("atan")
        elif t == "log":   self._wrap_func("log10")
        elif t == "ln":    self._wrap_func("log")
        elif t == "√":     self._wrap_func("sqrt")
        elif t == "∛":     self._wrap_func("cbrt")
        elif t == "x²":    self._power(2)
        elif t == "x³":    self._power(3)
        elif t == "xʸ":    self._append_raw("**")
        elif t == "1/x":   self._reciprocal()
        elif t == "n!":    self._factorial()
        elif t == "10ˣ":   self._wrap_func("pow10")
        elif t == "eˣ":    self._wrap_func("exp")
        elif t == "|x|":   self._wrap_func("fabs")
        # memoria
        elif t == "MC":    self._mem_clear()
        elif t == "MR":    self._mem_recall()
        elif t == "M+":    self._mem_add(+1)
        elif t == "M-":    self._mem_add(-1)

        self._refresh()

    # ── Operazioni su espressione ─────────────────────────────────────────────

    def _append_num(self, d):
        if self.new_num:
            self.expr = d
            self.new_num = False
        else:
            if self.expr == "0":
                self.expr = d
            else:
                self.expr += d

    def _append_dot(self):
        if self.new_num:
            self.expr = "0."
            self.new_num = False
            return
        # trova l'ultimo numero nell'espressione
        m = re.split(r"[\+\-\×\÷\(\)\%\*\/]", self.expr)
        last = m[-1] if m else ""
        if "." not in last:
            if self.expr == "" or self.expr[-1] in "+-×÷(":
                self.expr += "0."
            else:
                self.expr += "."

    def _append_op(self, op):
        self.new_num = False
        if self.expr == "" and op not in "(-":
            return
        if self.expr and self.expr[-1] in "+-×÷" and op not in "(-":
            self.expr = self.expr[:-1] + op
        else:
            self.expr += op

    def _append_raw(self, s):
        self.new_num = False
        self.expr += s

    def _insert_const(self, val):
        if self.new_num or self.expr == "0":
            self.expr = val
            self.new_num = False
        else:
            if self.expr and self.expr[-1] not in "+-×÷(":
                self.expr += "×"
            self.expr += val

    def _wrap_func(self, fn):
        """Antepone fn( all'espressione corrente e aggiunge )."""
        self.new_num = False
        if self.expr in ("", "0"):
            self.expr = f"{fn}("
        else:
            self.expr = f"{fn}({self.expr})"

    def _power(self, exp):
        if self.expr:
            self.expr = f"({self.expr})**{exp}"

    def _reciprocal(self):
        if self.expr:
            self.expr = f"1/({self.expr})"

    def _factorial(self):
        try:
            val = self._evaluate(self.expr)
            n = int(val)
            if n < 0:
                raise ValueError
            result = math.factorial(n)
            self.history_str = f"{self.expr}! ="
            self.expr = self._fmt(result)
            self.new_num = True
        except Exception:
            self.expr = "Errore"
            self.new_num = True

    def _negate(self):
        if self.expr and self.expr not in ("", "0", "Errore"):
            try:
                val = self._evaluate(self.expr)
                self.expr = self._fmt(-val)
            except Exception:
                if self.expr.startswith("-"):
                    self.expr = self.expr[1:]
                else:
                    self.expr = "-" + self.expr

    def _backspace(self):
        self.new_num = False
        if self.expr and self.expr not in ("Errore",):
            self.expr = self.expr[:-1]
        if self.expr == "":
            self.expr = "0"

    def _reset(self):
        self.expr = "0"
        self.history_str = ""
        self.new_num = False

    def _calc(self):
        if not self.expr or self.expr == "0":
            return
        try:
            result = self._evaluate(self.expr)
            self.history_str = self.expr + " ="
            self.expr = self._fmt(result)
            self.new_num = True
        except ZeroDivisionError:
            self.history_str = self.expr + " ="
            self.expr = "Divisione per 0"
            self.new_num = True
        except Exception:
            self.expr = "Errore"
            self.new_num = True

    # ── Valutazione espressione ───────────────────────────────────────────────

    def _evaluate(self, expr: str) -> float:
        """Converte la stringa visualizzata in una espressione Python valutabile."""
        e = expr
        # simboli → Python
        e = e.replace("×", "*").replace("÷", "/")
        e = e.replace("π", str(math.pi))
        # funzione cbrt (radice cubica)
        e = re.sub(r"cbrt\(", "(_cbrt)(", e)
        # funzione pow10
        e = re.sub(r"pow10\(", "(_pow10)(", e)
        # notazione scientifica display (es. 1e+3)
        e = re.sub(r"(\d)e\+", r"\1e", e)

        _cbrt  = lambda x: math.copysign(abs(x) ** (1/3), x)
        _pow10 = lambda x: 10 ** x

        # modalità gradi per funzioni trig
        if self.deg_mode:
            def _sin(x): return math.sin(math.radians(x))
            def _cos(x): return math.cos(math.radians(x))
            def _tan(x): return math.tan(math.radians(x))
            def _asin(x): return math.degrees(math.asin(x))
            def _acos(x): return math.degrees(math.acos(x))
            def _atan(x): return math.degrees(math.atan(x))
        else:
            _sin  = math.sin
            _cos  = math.cos
            _tan  = math.tan
            _asin = math.asin
            _acos = math.acos
            _atan = math.atan

        ns = {
            "sin": _sin, "cos": _cos, "tan": _tan,
            "sinh": math.sinh, "cosh": math.cosh, "tanh": math.tanh,
            "asin": _asin, "acos": _acos, "atan": _atan,
            "log": math.log, "log10": math.log10,
            "sqrt": math.sqrt, "exp": math.exp,
            "fabs": math.fabs,
            "_cbrt": _cbrt, "_pow10": _pow10,
            "pi": math.pi, "e": math.e,
            "__builtins__": {},
        }
        return eval(e, ns)  # noqa: S307

    # ── Formattazione numero ──────────────────────────────────────────────────

    @staticmethod
    def _fmt(val) -> str:
        if isinstance(val, float):
            if val == int(val) and abs(val) < 1e15:
                return str(int(val))
            # notazione scientifica se molto grande/piccolo
            if abs(val) >= 1e12 or (abs(val) < 1e-6 and val != 0):
                return f"{val:.6e}"
            return f"{val:.10g}"
        return str(val)

    # ── Memoria ───────────────────────────────────────────────────────────────

    def _mem_clear(self):
        self.mem = 0.0
        self.lbl_mem.config(text="")

    def _mem_recall(self):
        self.expr = self._fmt(self.mem)
        self.new_num = True

    def _mem_add(self, sign):
        try:
            val = self._evaluate(self.expr)
            self.mem += sign * val
            self.lbl_mem.config(text=f"M={self._fmt(self.mem)}")
        except Exception:
            pass

    # ── Gradi / Radianti ──────────────────────────────────────────────────────

    def _toggle_deg(self):
        self.deg_mode = not self.deg_mode
        label = "DEG" if self.deg_mode else "RAD"
        self.lbl_mode.config(text=label)
        self.buttons["DEG"].config(text=label)

    # ── Aggiornamento display ─────────────────────────────────────────────────

    def _refresh(self):
        display = self.expr if self.expr else "0"
        # trunca se troppo lungo
        if len(display) > 24:
            display = "…" + display[-23:]
        self.lbl_expr.config(text=display)
        self.lbl_hist.config(text=self.history_str)


if __name__ == "__main__":
    app = Calcolatrice()
    app.mainloop()
