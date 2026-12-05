import numpy as np
import matplotlib.pyplot as plt
from tkinter import *
from tkinter import ttk, scrolledtext
from sympy import symbols, Function, Eq, Derivative
import os

# --- Symbolic PDE setup ---
x, y, t = symbols('x y t')
T_sym = Function('T')(x, y, t)
alpha = symbols('alpha')

# Only heat equation is supported
heat_eq = Eq(Derivative(T_sym, t), alpha * (Derivative(T_sym, x, x) + Derivative(T_sym, y, y)))

# Preset material properties (thermal diffusivity in m^2/s)
material_diffusivities = {
    "Iron": 2.3e-5,
    "Copper": 1.1e-4,
    "Aluminum": 9.7e-5,
    "Water": 1.4e-7,
    "Air": 2.2e-5,
    "Custom": None
}

# --- Numerical Solver ---
def run_simulation(domain_type, bc_type, init_cond, nx, ny, total_time, dt, thermal_diffusivity):
    Lx, Ly = 0.1, 0.1  # domain size in meters (10cm x 10cm)
    dx = Lx / (nx - 1)
    dy = Ly / (ny - 1)
    nt = int(total_time / dt)
    T = np.zeros((ny, nx))

    # Stability check (CFL condition)
    max_dt = 0.5 * (1 / (1/dx**2 + 1/dy**2)) / thermal_diffusivity
    if dt > max_dt:
        print(f"⚠️ Warning: Chosen dt = {dt} may be unstable. Recommended max dt ≈ {max_dt:.5e}")

    # Initial conditions
    if init_cond == "Hot Spot":
        for j in range(ny):
            for i in range(nx):
                if (i - nx//2)**2 + (j - ny//2)**2 < (nx//10)**2:
                    T[j, i] = 373  # hot spot at 100°C
        T[T == 0] = 293  # rest at 20°C
    elif init_cond == "Gaussian":
        x_vals = np.linspace(0, Lx, nx)
        y_vals = np.linspace(0, Ly, ny)
        X, Y = np.meshgrid(x_vals, y_vals)
        T = 293 + 80 * np.exp(-((X - Lx/2)**2 + (Y - Ly/2)**2) / (0.01**2))
    elif init_cond == "Uniform":
        T[:] = 293  # uniform room temperature in Kelvin

    if bc_type == "Dirichlet":
        T[:, 0] = 293
        T[:, -1] = 293
        T[0, :] = 293
        T[-1, :] = 293

    cx, cy = nx // 2, ny // 2
    r = min(nx, ny) // 2 - 2

    center_temps = []
    times = []

    plt.ion()
    fig, ax = plt.subplots()
    vmin, vmax = 290, 380  # fixed realistic temperature scale
    from matplotlib import cm
    cmap = cm.get_cmap('inferno').copy()
    cmap.set_under('white')
    im = ax.imshow(T, origin='lower', cmap=cmap, extent=[0, Lx, 0, Ly], vmin=vmin, vmax=vmax)
    cbar = fig.colorbar(im, ax=ax)
    cbar.set_label("Temperature (K)")

    for step in range(nt):
        T_old = T.copy()
        for j in range(1, ny - 1):
            for i in range(1, nx - 1):
                if domain_type == "Circle" and (i - cx)**2 + (j - cy)**2 > r**2:
                    continue
                d2Tdx2 = (T_old[j, i+1] - 2*T_old[j, i] + T_old[j, i-1]) / dx**2
                d2Tdy2 = (T_old[j+1, i] - 2*T_old[j, i] + T_old[j-1, i]) / dy**2
                T[j, i] += dt * thermal_diffusivity * (d2Tdx2 + d2Tdy2)

        if bc_type == "Neumann":
            T[:, 0] = T[:, 1]
            T[:, -1] = T[:, -2]
            T[0, :] = T[1, :]
            T[-1, :] = T[-2, :]

        center_temps.append(T[cy, cx])
        times.append(step * dt)

        im.set_data(T)
        # Color scale fixed, no dynamic adjustment
        cbar.update_normal(im)
        ax.set_title(f"{domain_type} | {bc_type} | Time: {step * dt:.4f}s")
        fig.canvas.draw()
        fig.canvas.flush_events()

    plt.ioff()
    plt.show()

    # Plot temperature at center point over time
    plt.figure()
    plt.plot(times, center_temps, label="Center Temp")
    plt.xlabel("Time (s)")
    plt.ylabel("Temperature at Center (K)")
    plt.title("Center Point Temperature vs Time")
    plt.grid(True)
    plt.legend()
    plt.show()

# --- GUI Setup ---
def launch_gui():
    root = Tk()
    root.title("2D Heat Equation Solver")

    domain_var = StringVar(value="Rectangle")
    bc_var = StringVar(value="Dirichlet")
    init_var = StringVar(value="Hot Spot")
    material_var = StringVar(value="Iron")

    nx_var = IntVar(value=100)
    ny_var = IntVar(value=100)
    time_var = DoubleVar(value=10.0)
    dt_var = DoubleVar(value=0.01)
    alpha_var = DoubleVar(value=material_diffusivities["Iron"])

    Label(root, text="Domain Shape:").grid(row=0, column=0, sticky="w")
    ttk.Combobox(root, textvariable=domain_var, values=["Rectangle", "Circle"]).grid(row=0, column=1)

    Label(root, text="Boundary Condition:").grid(row=1, column=0, sticky="w")
    ttk.Combobox(root, textvariable=bc_var, values=["Dirichlet", "Neumann"]).grid(row=1, column=1)

    Label(root, text="Initial Condition:").grid(row=2, column=0, sticky="w")
    ttk.Combobox(root, textvariable=init_var, values=["Hot Spot", "Uniform", "Gaussian"]).grid(row=2, column=1)

    Label(root, text="Material:").grid(row=3, column=0, sticky="w")
    material_menu = ttk.Combobox(root, textvariable=material_var, values=list(material_diffusivities.keys()))
    material_menu.grid(row=3, column=1)

    Label(root, text="Grid Size nx:").grid(row=4, column=0, sticky="w")
    Entry(root, textvariable=nx_var).grid(row=4, column=1)

    Label(root, text="Grid Size ny:").grid(row=5, column=0, sticky="w")
    Entry(root, textvariable=ny_var).grid(row=5, column=1)

    Label(root, text="Max Simulation Time (s):").grid(row=6, column=0, sticky="w")
    Entry(root, textvariable=time_var).grid(row=6, column=1)

    Label(root, text="Time Step Size (dt):").grid(row=7, column=0, sticky="w")
    Entry(root, textvariable=dt_var).grid(row=7, column=1)

    Label(root, text="Thermal Diffusivity α (m²/s):").grid(row=8, column=0, sticky="w")
    Entry(root, textvariable=alpha_var).grid(row=8, column=1)

    equation_display = scrolledtext.ScrolledText(root, height=4, width=50)
    equation_display.grid(row=9, columnspan=2, pady=5)

    def update_equation_display():
        equation_display.delete("1.0", END)
        equation_display.insert(END, f"Solving the 2D heat equation:\n")
        equation_display.insert(END, f"∂T/∂t = α (∂²T/∂x² + ∂²T/∂y²)\n")
        equation_display.insert(END, f"\nFinite difference update:\n")
        equation_display.insert(END, f"T_new[j, i] = T_old[j, i] + dt * α * (d²T/dx² + d²T/dy²)")

    def run():
        from sympy import pi, sin, Derivative, Eq, Function, symbols

        # --- Fourier symbolic representation ---
        Lx, Ly = 1, 1
        x, y, t = symbols('x y t')
        m, n = symbols('m n', integer=True)
        alpha_sym = symbols('alpha')

        Tmn = Function('Tmn')(m, n, t)
        T_fourier = Tmn * sin(m * pi * x / Lx) * sin(n * pi * y / Ly)
        PDE_term = Derivative(Tmn, t)
        Laplacian_term = -alpha_sym * pi**2 * (m**2 + n**2) * Tmn
        ode_eq = Eq(PDE_term, Laplacian_term)

        equation_display.insert(END, "--- Fourier Series Representation ---")
        equation_display.insert(END, "T(x, y, t) = ΣΣ T_mn(t) · sin(mπx/Lx) · sin(nπy/Ly)")
        equation_display.insert(END, "ODE for each T_mn(t): dT_mn/dt = -α·π²·(m² + n²)·T_mn")
        equation_display.insert(END, f"Symbolic Equation: {ode_eq}")
        
        selected_material = material_var.get()
        alpha_value = material_diffusivities[selected_material] if selected_material != "Custom" else alpha_var.get()
        if selected_material != "Custom":
            alpha_var.set(alpha_value)
        update_equation_display()
        run_simulation(domain_var.get(), bc_var.get(), init_var.get(),
                       nx_var.get(), ny_var.get(), time_var.get(), dt_var.get(), alpha_var.get())

    Button(root, text="Run Simulation", command=run).grid(row=10, columnspan=2, pady=10)

    root.mainloop()

launch_gui()
