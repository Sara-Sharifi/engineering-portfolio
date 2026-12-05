import numpy as np
import matplotlib.pyplot as plt

# Parameters
D = 0.5  # Diffusion coefficient (µm^2/s)
Cs = 0.05  # Solute concentration at the interface (mole/m^3)
C_inf = 0.02  # Solute concentration in the bulk (mole/m^3)
initial_radius = 0.1  # Initial radius (µm)
t_start = 0.01  # Start time (s)
t_end = 100  # End time (s)
h = 1  # Time step (s)

# Differential equation: dr/dt = (D / r) * (Cs - C_inf)
def dr_dt(r):
    return (D / r) * (Cs - C_inf)

# 4th-order Runge-Kutta method
def runge_kutta_4(f, r0, t_start, t_end, h):
    """
    Solves an ODE using the 4th-order Runge-Kutta method.

    Parameters:
        f (function): The derivative function f(r, t).
        r0 (float): Initial value of the dependent variable.
        t_start (float): Starting time.
        t_end (float): Ending time.
        h (float): Step size.

    Returns:
        t_values (numpy.ndarray): Array of time values.
        r_values (numpy.ndarray): Array of solution values.
    """
    t_values = np.arange(t_start, t_end + h, h)
    r_values = np.zeros(len(t_values))
    r_values[0] = r0

    for i in range(1, len(t_values)):
        t = t_values[i - 1]
        r = r_values[i - 1]

        k1 = h * f(r)
        k2 = h * f(r + 0.5 * k1)
        k3 = h * f(r + 0.5 * k2)
        k4 = h * f(r + k3)

        r_values[i] = r + (k1 + 2 * k2 + 2 * k3 + k4) / 6

    return t_values, r_values

# Euler's method
def euler_method(f, r0, t_start, t_end, h):
    """
    Solves an ODE using Euler's method.

    Parameters:
        f (function): The derivative function f(r, t).
        r0 (float): Initial value of the dependent variable.
        t_start (float): Starting time.
        t_end (float): Ending time.
        h (float): Step size.

    Returns:
        t_values (numpy.ndarray): Array of time values.
        r_values (numpy.ndarray): Array of solution values.
    """
    t_values = np.arange(t_start, t_end + h, h)
    r_values = np.zeros(len(t_values))
    r_values[0] = r0

    for i in range(1, len(t_values)):
        t = t_values[i - 1]
        r = r_values[i - 1]
        r_values[i] = r + h * f(r)

    return t_values, r_values

# 2nd-order Runge-Kutta method (RK2)
def runge_kutta_2(f, r0, t_start, t_end, h):
    """
    Solves an ODE using the 2nd-order Runge-Kutta method.

    Parameters:
        f (function): The derivative function f(r, t).
        r0 (float): Initial value of the dependent variable.
        t_start (float): Starting time.
        t_end (float): Ending time.
        h (float): Step size.

    Returns:
        t_values (numpy.ndarray): Array of time values.
        r_values (numpy.ndarray): Array of solution values.
    """
    t_values = np.arange(t_start, t_end + h, h)
    r_values = np.zeros(len(t_values))
    r_values[0] = r0

    for i in range(1, len(t_values)):
        t = t_values[i - 1]
        r = r_values[i - 1]

        k1 = h * f(r)
        k2 = h * f(r + 0.5 * k1)

        r_values[i] = r + k2

    return t_values, r_values

# Analytical solution (if available, placeholder example)
def analytical_solution(t):
    """
    Placeholder for an analytical solution, if available.

    Parameters:
        t (numpy.ndarray): Array of time values.

    Returns:
        numpy.ndarray: Analytical solution values.
    """
    return initial_radius + 0.01 * np.sqrt(t)  # Example analytical growth law

# Solve the equation using different methods
t_rk4, r_rk4 = runge_kutta_4(dr_dt, initial_radius, t_start, t_end, h)
t_euler, r_euler = euler_method(dr_dt, initial_radius, t_start, t_end, h)
t_rk2, r_rk2 = runge_kutta_2(dr_dt, initial_radius, t_start, t_end, h)
analytical_values = analytical_solution(t_rk4)

# Compute errors for each method
absolute_error_rk4 = np.abs(r_rk4 - analytical_values)
relative_error_rk4 = absolute_error_rk4 / np.abs(analytical_values)

absolute_error_rk2 = np.abs(r_rk2 - analytical_values)
relative_error_rk2 = absolute_error_rk2 / np.abs(analytical_values)

absolute_error_euler = np.abs(r_euler - analytical_values)
relative_error_euler = absolute_error_euler / np.abs(analytical_values)

# Print a report
print("\nNumerical vs Analytical Solution Report:\n")

print("RK4 Method:")
print(f"{'Time (s)':>10} {'Numerical r(t) (µm)':>25} {'Analytical r(t) (µm)':>25} {'Absolute Error':>20} {'Relative Error (%)':>20}")
for t, r_num_rk4, r_ana, abs_err_rk4, rel_err_rk4 in zip(
    t_rk4, r_rk4, analytical_values, absolute_error_rk4, relative_error_rk4):
    print(f"{t:10.2f} {r_num_rk4:25.5f} {r_ana:25.5f} {abs_err_rk4:20.5f} {rel_err_rk4 * 100:20.5f}")

print("\nRK2 Method:")
print(f"{'Time (s)':>10} {'Numerical r(t) (µm)':>25} {'Analytical r(t) (µm)':>25} {'Absolute Error':>20} {'Relative Error (%)':>20}")
for t, r_num_rk2, r_ana, abs_err_rk2, rel_err_rk2 in zip(
    t_rk2, r_rk2, analytical_values, absolute_error_rk2, relative_error_rk2):
    print(f"{t:10.2f} {r_num_rk2:25.5f} {r_ana:25.5f} {abs_err_rk2:20.5f} {rel_err_rk2 * 100:20.5f}")

print("\nEuler Method:")
print(f"{'Time (s)':>10} {'Numerical r(t) (µm)':>25} {'Analytical r(t) (µm)':>25} {'Absolute Error':>20} {'Relative Error (%)':>20}")
for t, r_num_euler, r_ana, abs_err_euler, rel_err_euler in zip(
    t_euler, r_euler, analytical_values, absolute_error_euler, relative_error_euler):
    print(f"{t:10.2f} {r_num_euler:25.5f} {r_ana:25.5f} {abs_err_euler:20.5f} {rel_err_euler * 100:20.5f}")

# Plot the results
plt.figure(figsize=(16, 8))

# Subplot 1: Numerical vs Analytical Solution
plt.subplot(1, 2, 1)
plt.plot(t_rk4, r_rk4, label="RK4 Numerical Solution", linewidth=2)
plt.plot(t_euler, r_euler, label="Euler Numerical Solution", linestyle="--")
plt.plot(t_rk2, r_rk2, label="RK2 Numerical Solution", linestyle="-." )
plt.plot(t_rk4, analytical_values, label="Analytical Solution", linestyle=":")
plt.xlabel("Time (s)")
plt.ylabel("Radius (µm)")
plt.title("Growth of a Precipitate: Comparison of Methods")
plt.legend()
plt.grid()

# Subplot 2: Error Analysis (RK4)
plt.subplot(1, 2, 2)
plt.plot(t_rk4, absolute_error_rk4, label="RK4 Absolute Error", linewidth=2)
plt.plot(t_rk4, relative_error_rk4 * 100, label="RK4 Relative Error (%)", linestyle="--")
plt.xlabel("Time (s)")
plt.ylabel("Error")
plt.title("Error Analysis for RK4")
plt.legend()
plt.grid()

plt.tight_layout()
plt.show()
