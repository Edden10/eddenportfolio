import tkinter as tk
from tkinter import messagebox, ttk
from sympy import symbols, sympify, diff, lambdify, SympifyError
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

x = symbols('x')

# === Numerical Methods (Same as your current implementation, unchanged) ===
# ... keep all your method functions here (graphical_method, bisection_method, etc.) ...

# === GUI Class ===
class NumericalMethodsGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Numerical Methods Solver")
        self.root.geometry("1280x880")
        self.root.configure(bg="#1e1e2f")
        self.saved_equations = set()
        self.method_var = tk.StringVar(value="Graphical Method")
        self.create_widgets()

    def create_widgets(self):
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Treeview", font=("Segoe UI", 10), rowheight=25, fieldbackground="#f0f0f0", background="#f0f0f0")
        style.configure("Treeview.Heading", font=("Segoe UI", 10, "bold"), background="#4B6EAF", foreground="white")

        left_frame = tk.Frame(self.root, bg="#293241", bd=2, relief="ridge")
        left_frame.place(x=10, y=10, width=400, height=860)

        title = tk.Label(left_frame, text="Numerical Solver", font=("Segoe UI", 16, "bold"), bg="#293241", fg="white")
        title.pack(pady=15)

        # === Entry Widgets ===
        self.add_label_entry(left_frame, "Equation f(x):", "x**3 - 6*x**2 + 11*x - 6", "eq_entry")
        self.add_option_menu(left_frame, "Method:", ["Graphical Method", "Incremental Search", "Bisection Method", "Regula Falsi", "Newton-Raphson", "Secant Method"])
        self.add_label_entry(left_frame, "Initial guess xl / x0:", "", "xl_entry")
        self.add_label_entry(left_frame, "Initial guess xu / x1:", "", "xu_entry")
        self.add_label_entry(left_frame, "Delta (Incremental Search):", "0.5", "delta_entry")
        self.add_label_entry(left_frame, "Tolerance (%):", "0.5", "tol_entry")

        # === Buttons ===
        button_frame = tk.Frame(left_frame, bg="#293241")
        button_frame.pack(pady=20)
        for text, cmd in [("Solve", self.solve), ("Save Equation", self.save_equation), ("Show Saved Equations", self.show_saved_equations)]:
            tk.Button(button_frame, text=text, font=("Segoe UI", 10, "bold"), bg="#4CAF50", fg="white", width=22, command=cmd).pack(pady=5)

        # === Instructions ===
        tk.Label(left_frame, text="Instructions", bg="#293241", fg="white", font=("Segoe UI", 12, "bold")).pack(pady=(10, 2))
        instructions = (
            "1. Enter f(x) using 'x'.\n"
            "2. Choose method.\n"
            "3. Fill required inputs.\n"
            "4. Click 'Solve' to run.\n"
            "5. View graph and table."
        )
        tk.Label(left_frame, text=instructions, bg="#293241", fg="#dddddd", font=("Segoe UI", 9), justify="left").pack(pady=5)

        # === Plot and Table Frames ===
        self.graph_frame = tk.Frame(self.root, bg="white", bd=2, relief="groove")
        self.graph_frame.place(x=420, y=10, width=840, height=440)

        self.table_frame = tk.Frame(self.root, bg="white", bd=2, relief="groove")
        self.table_frame.place(x=420, y=470, width=840, height=400)

    def add_label_entry(self, parent, label, default_text, attr_name):
        tk.Label(parent, text=label, bg="#293241", fg="white", anchor="w").pack(padx=10, pady=(10, 2), anchor="w")
        entry = tk.Entry(parent, font=("Segoe UI", 10), width=28)
        entry.insert(0, default_text)
        entry.pack(padx=10, anchor="w")
        setattr(self, attr_name, entry)

    def add_option_menu(self, parent, label, options):
        tk.Label(parent, text=label, bg="#293241", fg="white", anchor="w").pack(padx=10, pady=(10, 2), anchor="w")
        option_menu = tk.OptionMenu(parent, self.method_var, *options)
        option_menu.config(font=("Segoe UI", 10), width=25)
        option_menu.pack(padx=10, anchor="w")

    def plot_graph(self, x_vals, y_vals, roots):
        for widget in self.graph_frame.winfo_children():
            widget.destroy()
        fig, ax = plt.subplots(figsize=(8, 4.2), dpi=100)
        ax.plot(x_vals, y_vals, label="f(x)", color="#1976D2")
        ax.axhline(0, color="black", lw=1)
        for r in roots:
            ax.plot(r, 0, 'ro')
            ax.annotate(f'{r:.4f}', (r, 0), textcoords="offset points", xytext=(0, 10), ha='center')
        ax.set_title("Graph of f(x)")
        ax.grid(True)
        fig.tight_layout()
        canvas = FigureCanvasTkAgg(fig, master=self.graph_frame)
        canvas.draw()
        canvas.get_tk_widget().pack()

    def show_table(self, headers, rows):
        for widget in self.table_frame.winfo_children():
            widget.destroy()
        tree = ttk.Treeview(self.table_frame, columns=headers, show="headings")
        vsb = ttk.Scrollbar(self.table_frame, orient="vertical", command=tree.yview)
        tree.configure(yscrollcommand=vsb.set)
        vsb.pack(side="right", fill="y")
        tree.pack(fill="both", expand=True)
        for h in headers:
            tree.heading(h, text=h)
            tree.column(h, anchor="center", stretch=True)
        for row in rows:
            tree.insert('', 'end', values=row)

    def save_equation(self):
        eq = self.eq_entry.get()
        if eq:
            self.saved_equations.add(eq)
            messagebox.showinfo("Saved", "Equation saved successfully.")

    def show_saved_equations(self):
        saved = "\n".join(self.saved_equations)
        messagebox.showinfo("Saved Equations", saved if saved else "No equations saved.")

    def solve(self):
        try:
            expr = sympify(self.eq_entry.get())
            f = lambdify(x, expr, "numpy")
        except SympifyError:
            messagebox.showerror("Error", "Invalid equation syntax.")
            return

        method = self.method_var.get()
        try:
            xl = float(self.xl_entry.get())
        except:
            xl = None
        try:
            xu = float(self.xu_entry.get())
        except:
            xu = None
        try:
            delta = float(self.delta_entry.get())
        except:
            delta = 0.5
        try:
            tol = float(self.tol_entry.get())
        except:
            tol = 0.5

        if method == "Graphical Method":
            x_vals, y_vals, roots = Graphical_method(f, xl, xu) # type: ignore
            self.plot_graph(x_vals, y_vals, roots)
            self.show_table(["Root Estimate"], [[r] for r in roots])

        elif method == "Incremental Search":
            roots, table = incremental_search(f, xl, xu, delta, tol) # type: ignore
            self.plot_graph(np.array([r[2] for r in table]), np.array([r[4] for r in table]), roots)
            headers = ["i", "Delta", "x0", "x1", "f(x0)", "f(x1)", "f(x0)*f(x1)"]
            self.show_table(headers, table)

        elif method == "Bisection Method":
            root, table = bisection_method(f, xl, xu, tol) # type: ignore
            self.plot_graph(*graphical_method(f, xl, xu)[:2], [root] if root else []) # type: ignore
            headers = ["i", "xl", "xu", "xr", "f(xr)", "Error (%)"]
            self.show_table(headers, table)

        elif method == "Regula Falsi":
            root, table = regula_falsi_method(f, xl, xu, tol) # type: ignore
            self.plot_graph(*graphical_method(f, xl, xu)[:2], [root] if root else []) # type: ignore
            headers = ["i", "xl", "xu", "xr", "f(xl)", "f(xu)", "f(xr)", "f(xl)*f(xr)", "Error (%)"]
            self.show_table(headers, table)

        elif method == "Newton-Raphson":
            root, table = newton_raphson_method(expr, xl, tol)  # type: ignore
            self.plot_graph(*graphical_method(f, xl-5, xl+5)[:2], [root] if root else []) # type: ignore
            headers = ["i", "x", "f(x)", "f'(x)", "Error (%)"]
            self.show_table(headers, table)

        elif method == "Secant Method":
            root, table = secant_method(f, xl, xu, tol)  # type: ignore
            self.plot_graph(*graphical_method(f, min(xl,xu)-5, max(xl,xu)+5)[:2], [root] if root else []) # type: ignore
            headers = ["i", "x0", "x1", "x2", "f(x0)", "f(x1)", "Error (%)"]
            self.show_table(headers, table)

# === Run App ===
if __name__ == "__main__":
    root = tk.Tk()
    app = NumericalMethodsGUI(root)
    root.mainloop()
