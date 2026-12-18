# Numerical modeling of precipitate growth

**Course:** Numerical Calculations  
**Project type:** Numerical modeling

**Tools and techniques:** Python • Euler method • RK2 • RK4 • error analysis

## Objective

Model the time evolution of a spherical precipitate in a metallic alloy under diffusion-controlled growth assumptions.

## Methodology

Implement Euler, second-order Runge–Kutta and fourth-order Runge–Kutta methods to solve the specified radius-evolution differential equation. Compare radius histories and absolute and relative errors against an assumed analytical reference growth law.

## Outcomes

The report presents growth and error plots and identifies RK4 as closest to the chosen reference in the reported test. The reference is an idealized assumed law, not an independently established exact solution of the stated equation.

## How to run

From this project directory, with Python 3 installed:

```bash
python -m pip install numpy matplotlib
python precipitate_growth.py
```

## Files

- [original-report.pdf](./original-report.pdf)
- [precipitate_growth.py](./precipitate_growth.py)

## Attribution

Sara Sharifi — K. N. Toosi University of Technology. For group work, consult the original report for co-authors and confirm publication permission.
