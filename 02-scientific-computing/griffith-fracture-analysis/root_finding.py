import numpy as np
import time
import matplotlib.pyplot as plt

def bisection_method(a, N, tolerance, max_iterations, lower, upper):
    history = []
    for iteration in range(max_iterations):
        midpoint = (lower + upper) / 2
        history.append(midpoint)
        if abs(midpoint**N - a) < tolerance:
            return midpoint, iteration + 1, history
        if midpoint**N > a:
            upper = midpoint
        else:
            lower = midpoint
    return None, max_iterations, history

def fixed_point(a, N, tolerance, max_iterations, initial_guess):
    history = [initial_guess]
    for iteration in range(max_iterations):
        if initial_guess <= 0:
            raise ValueError("Guess must be positive.")
        x_new = (a / (initial_guess ** (N - 1))) ** (1 / N)
        history.append(x_new)
        if abs(x_new - initial_guess) < tolerance:
            return x_new, iteration + 1, history
        initial_guess = x_new
    return None, max_iterations, history

def newtons_method(a, N, tolerance, max_iterations, initial_guess):
    history = [initial_guess]
    for iteration in range(max_iterations):
        x_new = ((N - 1) * initial_guess + a / initial_guess**(N - 1)) / N
        history.append(x_new)
        if abs(x_new - initial_guess) < tolerance:
            return x_new, iteration + 1, history
        initial_guess = x_new
    return None, max_iterations, history

def secant_method(a, N, tolerance, max_iterations, x0, x1):
    history = [x0, x1]
    for iteration in range(max_iterations):
        f_x0, f_x1 = x0**N - a, x1**N - a
        if f_x1 == f_x0:
            raise ValueError("Division by zero.")
        x_new = x1 - f_x1 * (x1 - x0) / (f_x1 - f_x0)
        history.append(x_new)
        if abs(x_new**N - a) < tolerance:
            return x_new, iteration + 1, history
        x0, x1 = x1, x_new
    return None, max_iterations, history

def false_position_method(a, N, tolerance, max_iterations, lower, upper):
    history = []
    f_lower = lower**N - a
    f_upper = upper**N - a
    
    if f_lower * f_upper > 0:
        raise ValueError("Function must change signs over the interval.")

    for iteration in range(max_iterations):
        x_new = upper - f_upper * (lower - upper) / (f_lower - f_upper)
        history.append(x_new)
        if abs(x_new**N - a) < tolerance:
            return x_new, iteration + 1, history

        f_new = x_new**N - a
        if f_lower * f_new < 0:
            upper = x_new
            f_upper = f_new
        else:
            lower = x_new
            f_lower = f_new
            
    return None, max_iterations, history

def plot_individual_method(history, a, N, method_name):
    x_values = np.linspace(min(history) - 1, max(history) + 1, 100)
    y_values = x_values**N - a
    
    plt.figure(figsize=(8, 5))
    plt.plot(x_values, y_values, label=f'f(x) = x^N - a', color='black')
    plt.axhline(0, color='red', lw=0.5, ls='--', label='y=0')
    
    for i, x in enumerate(history):
        plt.plot(x, x**N - a, 'o', label=f'{method_name.capitalize()} Iter {i+1}')
        plt.text(x, x**N - a, f'{x:.4f}', fontsize=9, ha='right')
        
    plt.title(f"{method_name.capitalize()} Method Plot")
    plt.xlabel('x')
    plt.ylabel('f(x) = x^N - a')
    plt.legend()
    plt.grid()
    plt.show()

def main():
    method = input("Choose a method (bisection, fixed_point, newton, secant, false_position, all): ").strip().lower()
    a = float(input("Enter a number (a): "))
    N = int(input("Enter an integer (N): "))
    tolerance = 10 ** int(input("Enter the exponent for tolerance (e.g., -3 for 1e-3): "))
    max_iterations = int(input("Enter the maximum number of iterations: "))
    
    methods = ["bisection", "fixed_point", "newton", "secant", "false_position"] if method == "all" else [method]
    results = {}
    all_histories = {m: [] for m in methods}

    for method in methods:
        print(f"\nExecuting {method.capitalize()} method...")
        while True:
            start_time = time.time()
            try:
                if method == "bisection":
                    lower = float(input("Enter lower bound: "))
                    upper = float(input("Enter upper bound: "))
                    result, iterations, history = bisection_method(a, N, tolerance, max_iterations, lower, upper)
                elif method == "fixed_point":
                    initial_guess = float(input("Enter initial guess (positive): "))
                    result, iterations, history = fixed_point(a, N, tolerance, max_iterations, initial_guess)
                elif method == "newton":
                    initial_guess = float(input("Enter initial guess: "))
                    result, iterations, history = newtons_method(a, N, tolerance, max_iterations, initial_guess)
                elif method == "secant":
                    x0 = float(input("Enter first initial guess: "))
                    x1 = float(input("Enter second initial guess: "))
                    result, iterations, history = secant_method(a, N, tolerance, max_iterations, x0, x1)
                elif method == "false_position":
                    lower = float(input("Enter lower bound: "))
                    upper = float(input("Enter upper bound: "))
                    f_lower = lower**N - a
                    f_upper = upper**N - a
                    if f_lower * f_upper > 0:
                        print("Function must change signs over the interval. Please provide new bounds.")
                        continue
                    result, iterations, history = false_position_method(a, N, tolerance, max_iterations, lower, upper)

                exec_time = time.time() - start_time
                results[method] = (result, iterations, exec_time)
                all_histories[method] = history

                if result is not None:
                    print(f"{method.capitalize()} Result: {result:.10f} found in {iterations} iterations ({exec_time:.6f} seconds)\n")
                    plot_individual_method(history, a, N, method)
                    break
                else:
                    print(f"{method.capitalize()} did not converge in {max_iterations} iterations. Please provide new guesses.")
            except Exception as e:
                print(f"{method.capitalize()} Error: {e}")
                break

    if "all" in methods:
        print("\n=== Efficiency Comparison ===")
        print(f"{'Method':<20}{'Result':<25}{'Iterations':<15}{'Execution Time (s)':<20}")
        print("=" * 80)
        
        sorted_results = sorted(results.items(), key=lambda x: x[1][1])
        
        for method, (result, iterations, exec_time) in sorted_results:
            print(f"{method.capitalize():<20}{str(result):<25}{iterations:<15}{exec_time:.6f}")

        # Final plot with all methods
        plt.figure(figsize=(10, 6))
        colors = ['blue', 'green', 'orange', 'purple', 'brown']
        
        for i, method in enumerate(methods):
            history = all_histories[method]
            if history:
                x_values = np.linspace(min(history) - 1, max(history) + 1, 100)
                y_values = x_values**N - a
                
                plt.plot(x_values, y_values, label=f'f(x) = x^N - a (Method: {method.capitalize()})', color=colors[i % len(colors)], alpha=0.5)
                plt.scatter(history, [x**N - a for x in history], color=colors[i % len(colors)], edgecolor='black', label=f'{method.capitalize()} Points')
                
                for j, x in enumerate(history):
                    plt.text(x, x**N - a, f'{x:.4f}', fontsize=9, ha='right')

        plt.axhline(0, color='red', lw=0.5, ls='--', label='y=0')
        plt.title("All Methods Comparison")
        plt.xlabel('x')
        plt.ylabel('f(x) = x^N - a')
        plt.legend()
        plt.grid()
        plt.show()

if __name__ == "__main__":
    main()