
import tkinter as tk
from tkinter import ttk, messagebox
import random

import matplotlib
matplotlib.use("TkAgg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


class SalesAnalytics:

    def __init__(self, root):
        self.root = root
        self.root.title("Sales Analytics - Analýza predaja")
        self.root.geometry("1200x780")
        self.root.minsize(1000, 700)
        self.root.configure(bg="#F1F4F9")

        # Hlavné údaje
        self.sales = []
        self.calculated_sales = []
        self.growth_rate = 10

        # Farby
        self.blue = "#3478D4"
        self.green = "#20A77B"
        self.dark = "#243247"
        self.bg = "#F1F4F9"

        self.setup_styles()
        self.create_interface()
        self.generate_data()

    def setup_styles(self):

        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "TButton",
            font=("Arial", 10, "bold"),
            padding=9
        )

        style.configure(
            "TLabel",
            background=self.bg,
            foreground=self.dark,
            font=("Arial", 10)
        )

        style.configure(
            "Title.TLabel",
            font=("Arial", 23, "bold"),
            foreground=self.dark
        )

        style.configure(
            "Card.TFrame",
            background="white"
        )

    def create_interface(self):

        # Hlavička
        header = tk.Frame(self.root, bg=self.bg)
        header.pack(fill="x", padx=25, pady=20)

        tk.Label(
            header,
            text="SALES ANALYTICS",
            font=("Arial", 24, "bold"),
            bg=self.bg,
            fg=self.dark
        ).pack(anchor="w")

        tk.Label(
            header,
            text="Systém generovania a analýzy údajov o predaji",
            font=("Arial", 11),
            bg=self.bg,
            fg="#718096"
        ).pack(anchor="w", pady=5)

        # Hlavný kontajner
        main = tk.Frame(self.root, bg=self.bg)
        main.pack(fill="both", expand=True, padx=25, pady=5)

        # Ľavý panel
        left = tk.Frame(main, bg=self.bg, width=310)
        left.pack(side="left", fill="y", padx=(0, 15))
        left.pack_propagate(False)

        # Pravý panel
        right = tk.Frame(main, bg=self.bg)
        right.pack(side="right", fill="both", expand=True)

        # Správa údajov
        self.create_section(left, "SPRÁVA ÚDAJOV")

        tk.Button(
            left,
            text="⟳  Generovať 50 predajov",
            bg=self.blue,
            fg="white",
            font=("Arial", 10, "bold"),
            relief="flat",
            cursor="hand2",
            command=self.generate_data
        ).pack(fill="x", pady=10)

        # Parametre výpočtu
        self.create_section(left, "PARAMETRE VÝPOČTU")

        tk.Label(
            left,
            text="Percentuálny nárast predaja (%)",
            bg=self.bg,
            fg=self.dark,
            font=("Arial", 10)
        ).pack(anchor="w", pady=(5, 4))

        self.rate_entry = ttk.Entry(left, font=("Arial", 11))
        self.rate_entry.insert(0, "10")
        self.rate_entry.pack(fill="x", pady=5)

        tk.Button(
            left,
            text="Vypočítať všetky predaje",
            bg=self.green,
            fg="white",
            font=("Arial", 10, "bold"),
            relief="flat",
            cursor="hand2",
            command=self.calculate_all
        ).pack(fill="x", pady=10)

        # Vlastný výpočet
        self.create_section(left, "VLASTNÝ VÝPOČET")

        tk.Label(
            left,
            text="Zadajte sumu predaja (€):",
            bg=self.bg,
            fg=self.dark
        ).pack(anchor="w", pady=(5, 4))

        self.amount_entry = ttk.Entry(left, font=("Arial", 11))
        self.amount_entry.pack(fill="x", pady=5)

        tk.Label(
            left,
            text="Percentuálny nárast (%):",
            bg=self.bg,
            fg=self.dark
        ).pack(anchor="w", pady=(5, 4))

        self.custom_rate_entry = ttk.Entry(left, font=("Arial", 11))
        self.custom_rate_entry.insert(0, "10")
        self.custom_rate_entry.pack(fill="x", pady=5)

        tk.Button(
            left,
            text="Vypočítať",
            bg=self.blue,
            fg="white",
            font=("Arial", 10, "bold"),
            relief="flat",
            cursor="hand2",
            command=self.calculate_custom
        ).pack(fill="x", pady=10)

        self.result_label = tk.Label(
            left,
            text="Výsledok sa zobrazí tu",
            bg="white",
            fg=self.dark,
            font=("Arial", 11, "bold"),
            padx=10,
            pady=15,
            wraplength=270
        )
        self.result_label.pack(fill="x", pady=5)

        # Informácie o vzorci
        tk.Label(
            left,
            text="Vzorec:\nS = P × (1 + r / 100)\n\nP — pôvodná suma\nr — percentuálny nárast",
            bg=self.bg,
            fg="#718096",
            font=("Arial", 9),
            justify="left"
        ).pack(anchor="w", pady=15)

        # Štatistické karty
        self.create_section(right, "ŠTATISTIKA PREDAJA")

        cards = tk.Frame(right, bg=self.bg)
        cards.pack(fill="x", pady=10)

        self.stat_labels = {}

        statistics = [
            ("Priemerný predaj", "average", self.blue),
            ("Maximum", "maximum", self.green),
            ("Minimum", "minimum", "#9B70D4"),
            ("Celkový objem", "total", "#D69A30")
        ]

        for i, (title, key, color) in enumerate(statistics):

            card = tk.Frame(
                cards,
                bg="white",
                padx=12,
                pady=15
            )
            card.grid(
                row=0,
                column=i,
                sticky="nsew",
                padx=5
            )

            cards.columnconfigure(i, weight=1)

            tk.Label(
                card,
                text=title,
                bg="white",
                fg="#718096",
                font=("Arial", 9)
            ).pack(anchor="w")

            value_label = tk.Label(
                card,
                text="0 €",
                bg="white",
                fg=color,
                font=("Arial", 17, "bold")
            )
            value_label.pack(anchor="w", pady=7)

            self.stat_labels[key] = value_label

        # Graf
        self.create_section(right, "GRAF POROVNANIA PREDAJA")

        self.figure, self.ax = plt.subplots(figsize=(8, 4.3))

        self.figure.patch.set_facecolor("white")
        self.ax.set_facecolor("white")

        self.canvas = FigureCanvasTkAgg(
            self.figure,
            master=right
        )

        self.canvas.get_tk_widget().pack(
            fill="both",
            expand=True,
            pady=10
        )

        # Zoradené údaje
        self.sorted_label = tk.Label(
            right,
            text="Zoradené hodnoty: čaká sa na generovanie...",
            bg="white",
            fg=self.dark,
            font=("Arial", 9),
            wraplength=800,
            justify="left",
            padx=10,
            pady=10
        )
        self.sorted_label.pack(fill="x", pady=5)

        # Stav programu
        self.status = tk.Label(
            self.root,
            text="Program je pripravený na použitie",
            bg="#E4EAF2",
            fg=self.dark,
            anchor="w",
            padx=20,
            pady=8,
            font=("Arial", 9)
        )
        self.status.pack(fill="x", side="bottom")

    def create_section(self, parent, title):

        tk.Label(
            parent,
            text=title,
            bg=self.bg,
            fg=self.dark,
            font=("Arial", 11, "bold")
        ).pack(anchor="w", pady=(10, 5))

    # Generovanie 50 náhodných hodnôt
    def generate_data(self):

        self.sales = [
            random.randint(50, 500)
            for _ in range(50)
        ]

        self.calculated_sales = []

        self.update_statistics()
        self.update_sorted_values()
        self.update_graph()

        self.result_label.config(
            text="Nové údaje boli úspešne vygenerované!"
        )

        self.status.config(
            text="Bolo vygenerovaných 50 náhodných hodnôt predaja."
        )

    # Spracovanie percentuálnej hodnoty
    def get_rate(self):

        try:
            rate = float(self.rate_entry.get())

            if not 0 <= rate <= 1000:
                raise ValueError

            return rate

        except ValueError:
            messagebox.showerror(
                "Chyba",
                "Zadajte platné percento od 0 do 1000."
            )
            return None

    # Výpočet pre všetkých 50 hodnôt
    def calculate_all(self):

        if not self.sales:
            return

        rate = self.get_rate()

        if rate is None:
            return

        self.growth_rate = rate

        self.calculated_sales = [
            value * (1 + rate / 100)
            for value in self.sales
        ]

        self.update_graph()

        self.status.config(
            text=f"Výpočet bol dokončený. Nárast predaja: {rate}%"
        )

    # Výpočet pre používateľom zadané číslo
    def calculate_custom(self):

        try:
            amount = float(self.amount_entry.get())
            rate = float(self.custom_rate_entry.get())

            if amount < 0 or not 0 <= rate <= 1000:
                raise ValueError

            result = amount * (1 + rate / 100)

            self.result_label.config(
                text=(
                    f"Pôvodná suma: {amount:.2f} €\n"
                    f"Nárast: {rate:.2f}%\n"
                    f"Výsledok: {result:.2f} €"
                ),
                fg=self.green
            )

            self.status.config(
                text="Vlastný výpočet bol úspešne vykonaný."
            )

        except ValueError:
            messagebox.showerror(
                "Chyba",
                "Zadajte správnu sumu a percento."
            )

    # Štatistické operácie s poľom
    def update_statistics(self):

        if not self.sales:
            return

        average = sum(self.sales) / len(self.sales)
        maximum = max(self.sales)
        minimum = min(self.sales)
        total = sum(self.sales)

        self.stat_labels["average"].config(
            text=f"{average:.2f} €"
        )

        self.stat_labels["maximum"].config(
            text=f"{maximum} €"
        )

        self.stat_labels["minimum"].config(
            text=f"{minimum} €"
        )

        self.stat_labels["total"].config(
            text=f"{total} €"
        )

    # Zoradenie poľa
    def update_sorted_values(self):

        sorted_sales = sorted(self.sales)

        text = "Zoradené predaje (od najmenšieho po najväčšie):\n"

        text += ", ".join(
            f"{value} €" for value in sorted_sales
        )

        self.sorted_label.config(text=text)

    # Vytvorenie grafu
    def update_graph(self):

        self.ax.clear()

        numbers = list(range(1, len(self.sales) + 1))

        self.ax.plot(
            numbers,
            self.sales,
            color=self.blue,
            linewidth=2,
            marker="o",
            markersize=3,
            label="Pôvodné predaje"
        )

        if self.calculated_sales:

            self.ax.plot(
                numbers,
                self.calculated_sales,
                color=self.green,
                linewidth=2,
                marker="o",
                markersize=3,
                label="Predaje po zvýšení"
            )

        self.ax.set_title(
            "Porovnanie hodnôt predaja",
            fontsize=12,
            fontweight="bold"
        )

        self.ax.set_xlabel("Číslo predaja")
        self.ax.set_ylabel("Suma (€)")

        self.ax.grid(
            True,
            linestyle="--",
            alpha=0.3
        )

        self.ax.legend(loc="upper left")

        self.figure.tight_layout()
        self.canvas.draw()


# Spustenie programu
if __name__ == "__main__":

    root = tk.Tk()

    app = SalesAnalytics(root)

    root.mainloop()

