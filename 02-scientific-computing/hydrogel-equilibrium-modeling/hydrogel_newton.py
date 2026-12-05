import numpy as np
import matplotlib.pyplot as plt
import csv

# Constants from the image
c_plus_bar = 0.001  # mole/litre
pH = 9  # External pH (adjusted below to ensure it is between 2 and 8)

# Ensure pH is within bounds
if pH < 2:
    pH = 2
elif pH > 8:
    pH = 8

c_H_plus_bar = 10 ** (-pH)  # External hydrogen ion concentration
c_minus_bar = c_plus_bar + c_H_plus_bar  # External negative ion concentration
constant = 10 ** (-4.3)  # Equilibrium constant

# Function to calculate the equilibrium equation
def equilibrium(c_H_plus):
    c_plus = (c_H_plus / c_H_plus_bar) * c_plus_bar
    c_minus = (c_H_plus_bar / c_H_plus) * c_minus_bar
    numerator = c_H_plus * (c_H_plus + c_plus - c_minus)
    denominator = 10 - (c_H_plus + c_plus - c_minus)
    return numerator / denominator - constant

# Derivative of the equilibrium function for Newton-Raphson method
def derivative(c_H_plus):
    c_plus = (c_H_plus / c_H_plus_bar) * c_plus_bar
    c_minus = (c_H_plus_bar / c_H_plus) * c_minus_bar
    d_c_plus = c_plus_bar / c_H_plus_bar  # Derivative of c_plus with respect to c_H_plus
    d_c_minus = -c_minus_bar / (c_H_plus ** 2)  # Derivative of c_minus with respect to c_H_plus

    numerator = c_H_plus * (c_H_plus + c_plus - c_minus)
    denominator = 10 - (c_H_plus + c_plus - c_minus)

    # Derivative of numerator
    d_numerator = (1 + d_c_plus - d_c_minus) * c_H_plus + (c_H_plus + c_plus - c_minus)

    # Derivative of denominator
    d_denominator = -(1 + d_c_plus - d_c_minus)

    return (d_numerator * denominator - numerator * d_denominator) / (denominator ** 2)

# Newton-Raphson method to find c_H_plus
def newton_raphson(initial_guess, tol, max_iter):
    c_H_plus = initial_guess
    iterations = 0
    results = []

    for i in range(max_iter):
        f_val = equilibrium(c_H_plus)
        f_prime = derivative(c_H_plus)
        error_abs = abs(f_val)  # Absolute error
        error_rel = abs(f_val / c_H_plus) if c_H_plus != 0 else 0  # Relative error
        pH_level = -np.log10(c_H_plus) if c_H_plus > 0 else None  # Calculate pH

        # Calculate c_plus and c_minus based on c_H_plus
        c_plus = (c_H_plus / c_H_plus_bar) * c_plus_bar
        c_minus = (c_H_plus_bar / c_H_plus) * c_minus_bar

        # Record the iteration details
        results.append((i + 1, c_H_plus, c_plus, c_minus, pH_level, error_abs, error_rel))

        if error_abs < tol:
            return c_H_plus, results, i + 1  # Return the solution, results, and total iterations

        c_H_plus -= f_val / f_prime
        iterations += 1

    raise ValueError("Newton-Raphson method did not converge")

# Get user inputs for initial guess, tolerance, and max iterations
def parse_input(prompt):
    try:
        user_input = input(prompt).replace("^", "**").replace("e-", "1e-").replace("1^-", "1e-")
        return float(eval(user_input))
    except Exception:
        print("Invalid input. Please use proper scientific notation (e.g., e-5 for 10^-5).")
        return parse_input(prompt)

print("Enter inputs in scientific notation (e.g., e-5 for 10^-5):")
initial_guess = parse_input("Enter initial guess for c_H+ (e.g., e-5): ")
tolerance = parse_input("Enter tolerance for convergence (e.g., e-8): ")

try:
    max_iterations = int(input("Enter the maximum number of iterations (e.g., 100): "))
except ValueError:
    print("Invalid input. Please enter an integer.")
    max_iterations = int(input("Enter the maximum number of iterations (e.g., 100): "))

# Calculate c_H_plus
try:
    c_H_plus_solution, iteration_results, total_iterations = newton_raphson(initial_guess, tolerance, max_iterations)
    print(f"\nFinal Results:")
    print(f"Total Iterations: {total_iterations}")
    print(f"Hydrogen ion concentration (c_H+): {c_H_plus_solution:.6e}")
    print(f"Positive ion concentration (c+): {iteration_results[-1][2]:.6e}")
    print(f"Negative ion concentration (c-): {iteration_results[-1][3]:.6e}")
except ValueError as e:
    print(f"\nError: {e}")
    exit()

# Print iteration results
print("\nIteration Results:")
print("Iter | c_H+ (mol/L)   | c+ (mol/L)     | c- (mol/L)     | pH      | Abs Error   | Rel Error")
print("-------------------------------------------------------------------------------")
for iteration, c_H_plus, c_plus, c_minus, pH_level, error_abs, error_rel in iteration_results:
    print(f"{iteration:4d} | {c_H_plus:.6e} | {c_plus:.6e} | {c_minus:.6e} | {pH_level:.2f} | {error_abs:.6e} | {error_rel:.6e}")

# Generate a plot of c_H+, c+, and c- as a function of pH
pH_values = np.linspace(2, 8, 100)  # pH range
c_H_plus_values = 10 ** (-pH_values)
c_plus_values = (c_H_plus_values / c_H_plus_bar) * c_plus_bar
c_minus_values = (c_H_plus_bar / c_H_plus_values) * c_minus_bar

plt.figure(figsize=(12, 6))
plt.subplot(1, 2, 1)
plt.plot(pH_values, c_H_plus_values, label='$c_{H^+}$ (Hydrogen ions)', color='red')
plt.plot(pH_values, c_plus_values, label='$c_{+}$ (Positive ions)', color='blue')
plt.plot(pH_values, c_minus_values, label='$c_{-}$ (Negative ions)', color='green')
plt.yscale('log')
plt.xlabel("pH")
plt.ylabel("Concentration (mol/L)")
plt.title("Concentrations of $c_{H^+}$, $c_{+}$, and $c_{-}$ (Log Scale)")
plt.legend()
plt.grid(True, which="both", linestyle='--', linewidth=0.5)

plt.tight_layout()
plt.show()
