import numpy as np
import matplotlib.pyplot as plt
from tkinter import *
from tkinter import ttk, messagebox
from sympy import symbols, fourier_series, FourierTransform, InverseFourierTransform, lambdify, sympify, pi, latex, pretty, integrate, sin, cos
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import os
import subprocess

x, t, w = symbols('x t w')

class FourierApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Fourier Analysis Tool")
        self.root.geometry("1000x850")
        self.create_widgets()

    def create_widgets(self):
        frame_top = Frame(self.root)
        frame_top.pack(pady=10)

        Label(frame_top, text="Function Input (use correct variable):", font=("Arial", 12, "bold")).grid(row=0, column=0, sticky="w")
        self.func_entry = Entry(frame_top, width=70, font=("Arial", 12))
        self.func_entry.insert(0, "sin(x)")
        self.func_entry.grid(row=0, column=1, padx=10)

        Label(frame_top, text="Period (for Fourier Series, use π as 'pi'):", font=("Arial", 12)).grid(row=1, column=0, sticky="w")
        self.period_entry = Entry(frame_top, width=20, font=("Arial", 12))
        self.period_entry.insert(0, "2*pi")
        self.period_entry.grid(row=1, column=1, sticky="w")

        self.method = StringVar(value="series")
        method_frame = LabelFrame(self.root, text="Select Operation", font=("Arial", 12, "bold"))
        method_frame.pack(pady=5)

        Label(method_frame, text="🟦 Fourier Series: use variable `x`", font=("Arial", 11)).pack(anchor=W, padx=10)
        Label(method_frame, text="🟩 Fourier Transform: use variable `t`", font=("Arial", 11)).pack(anchor=W, padx=10)
        Label(method_frame, text="🟥 Inverse Fourier Transform: use variable `w`", font=("Arial", 11)).pack(anchor=W, padx=10)

        for text, val in [("Fourier Series", "series"), ("Fourier Transform", "transform"), ("Inverse Fourier Transform", "inverse")]:
            ttk.Radiobutton(method_frame, text=text, variable=self.method, value=val).pack(anchor=W, padx=20)

        Button(self.root, text="Compute & Plot", font=("Arial", 12, "bold"), command=self.compute).pack(pady=10)

        self.output = Text(self.root, height=12, wrap=WORD, font=("Courier New", 11))
        self.output.pack(fill=BOTH, padx=10, pady=5, expand=False)

        self.canvas_frame = Frame(self.root)
        self.canvas_frame.pack(fill=BOTH, expand=True)

    def compute(self):
        self.output.delete(1.0, END)
        for widget in self.canvas_frame.winfo_children():
            widget.destroy()

        try:
            func_text = self.func_entry.get()
            f_expr = sympify(func_text)
        except:
            messagebox.showerror("Input Error", "Invalid function expression.")
            return

        method = self.method.get()
        fig, ax = plt.subplots(figsize=(8, 4))

        self.output.insert(END, f"📌 Original Function:\n  {f_expr}\n\n")
        extra_coeffs = None

        if method == "series":
            try:
                period = sympify(self.period_entry.get())
                fs = fourier_series(f_expr, (x, -period / 2, period / 2)).truncate(n=5)
                f_lamb = lambdify(x, f_expr, 'numpy')
                fs_lamb = lambdify(x, fs, 'numpy')
                x_vals = np.linspace(-float(period), float(period), 1000)

                ax.plot(x_vals, f_lamb(x_vals), label="Original f(x)", linestyle="--")
                ax.plot(x_vals, fs_lamb(x_vals), label="Fourier Series", linewidth=2)

                self.output.insert(END, f"🧮 Period: T = {period}\n")
                self.output.insert(END, f"📘 Fourier Series (n=5 terms):\n")
                self.output.insert(END, pretty(fs, use_unicode=True) + "\n\n")
                self.output.insert(END, f"📘 LaTeX:\n  f(x) ≈ {latex(fs)}\n")

                L = period / 2
                w0 = 2 * pi / period
                a0 = (1 / period) * integrate(f_expr, (x, -L, L))
                a_vals = [(1 / L) * integrate(f_expr * cos(n * w0 * x), (x, -L, L)) for n in range(1, 4)]
                b_vals = [(1 / L) * integrate(f_expr * sin(n * w0 * x), (x, -L, L)) for n in range(1, 4)]

                extra_coeffs = {
                    "a0": a0,
                    "a_n": a_vals,
                    "b_n": b_vals,
                    "w0": w0,
                    "L": L
                }

                self.generate_report("Fourier Series (Truncated to n=5)", f_expr, fs, latex(fs), fig, extra_coeffs)

            except Exception as e:
                self.output.insert(END, f"❌ Error in Fourier Series: {str(e)}\n")

        elif method == "transform":
            try:
                ft = FourierTransform(f_expr, t, w).doit()
                f_lamb = lambdify(t, f_expr, 'numpy')
                t_vals = np.linspace(-10, 10, 1000)
                ax.plot(t_vals, f_lamb(t_vals), label="Original f(t)", linestyle="--")

                self.output.insert(END, "📘 Fourier Transform:\n")
                self.output.insert(END, pretty(ft, use_unicode=True) + "\n\n")
                self.output.insert(END, f"📘 LaTeX:\n  F(ω) = {latex(ft)}\n")

                try:
                    ft_lamb = lambdify(w, ft, 'numpy')
                    w_vals = np.linspace(-10, 10, 1000)
                    ax.plot(w_vals, np.abs(ft_lamb(w_vals)), label="|F(ω)|", linewidth=2)
                except:
                    self.output.insert(END, "⚠️ Cannot numerically evaluate FT.\n")

                self.generate_report("Fourier Transform", f_expr, ft, latex(ft), fig)

            except Exception as e:
                self.output.insert(END, f"❌ Error in Fourier Transform: {str(e)}\n")

        elif method == "inverse":
            try:
                ft_expr = f_expr
                inv = InverseFourierTransform(ft_expr, w, t).doit()

                t_vals = np.linspace(-10, 10, 1000)
                try:
                    inv_lamb = lambdify(t, inv, 'numpy')
                    ax.plot(t_vals, inv_lamb(t_vals), label="Inverse FT f(t)", linewidth=2)
                except:
                    y_vals = [float(inv.subs(t, val).evalf()) if inv.subs(t, val).is_real else 0 for val in t_vals]
                    ax.plot(t_vals, y_vals, label="Inverse FT f(t)", linewidth=2)

                self.output.insert(END, "📘 Inverse Fourier Transform:\n")
                self.output.insert(END, pretty(inv, use_unicode=True) + "\n\n")
                self.output.insert(END, f"📘 LaTeX:\n  f(t) = {latex(inv)}\n")

                self.generate_report("Inverse Fourier Transform", f_expr, inv, latex(inv), fig)

            except Exception as e:
                self.output.insert(END, f"❌ Error in Inverse Fourier Transform: {str(e)}\n")

        ax.set_title("Fourier Analysis")
        ax.set_xlabel("x / t")
        ax.set_ylabel("Amplitude")
        ax.legend()
        ax.grid(True)

        canvas = FigureCanvasTkAgg(fig, master=self.canvas_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=BOTH, expand=True)

    def generate_report(self, method_name, original_expr, result_expr, latex_result, fig, extra_coeffs=None):
        image_path = "fourier_plot.png"
        fig.savefig(image_path)

        tex_lines = [
            r"\documentclass{article}",
            r"\usepackage{amsmath,amsfonts,graphicx}",
            r"\title{Fourier Analysis Report}",
            r"\author{FourierApp}",
            r"\begin{document}",
            r"\maketitle",
            r"\section*{Original Function}",
            r"\begin{equation}",
            f"f(x) = {latex(original_expr)}",
            r"\end{equation}",
            r"\section*{Operation}",
            method_name,
            r"\section*{Result}",
            r"\begin{equation}",
            latex_result,
            r"\end{equation}",
        ]

        if method_name.startswith("Fourier Series") and extra_coeffs:
            tex_lines += [
                r"\section*{Fourier Series Coefficients}",
                r"\begin{align*}",
                rf"a_0 &= {latex(extra_coeffs['a0'])} \\"
            ]
            for i, a in enumerate(extra_coeffs["a_n"], 1):
                tex_lines.append(rf"a_{{{i}}} &= {latex(a)} \\")
            for i, b in enumerate(extra_coeffs["b_n"], 1):
                tex_lines.append(rf"b_{{{i}}} &= {latex(b)} \\")
            tex_lines += [
                rf"\omega_0 &= {latex(extra_coeffs['w0'])} \\",
                rf"L &= {latex(extra_coeffs['L'])}",
                r"\end{align*}"
            ]

        tex_lines += [
            r"\section*{Graphical Representation}",
            r"\begin{center}",
            rf"\includegraphics[width=0.85\textwidth]{{{image_path}}}",
            r"\end{center}",
            r"\end{document}"
        ]

        with open("fourier_report.tex", "w", encoding="utf-8") as f:
            f.write('\n'.join(tex_lines))

        try:
            subprocess.run(["pdflatex", "fourier_report.tex"], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            for ext in [".aux", ".log", ".out"]:
                try:
                    os.remove(f"fourier_report{ext}")
                except:
                    pass
            messagebox.showinfo("PDF Created", "✅ PDF report saved as 'fourier_report.pdf'")
        except Exception as e:
            messagebox.showwarning("LaTeX Error", f"⚠️ Could not compile PDF.\nMake sure pdflatex is installed.\n{e}")

if __name__ == "__main__":
    root = Tk()
    app = FourierApp(root)
    root.mainloop()
