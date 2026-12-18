# Ionic equilibrium modeling in hydrogels

**Course:** Numerical Calculations  
**Project type:** Numerical modeling

**Tools and techniques:** Python • Donnan equilibrium • Newton–Raphson

## Objective

Calculate hydrogen, positive and negative ion concentrations in a hydrogel as functions of solution pH.

## Methodology

Formulate the nonlinear equilibrium relation from Donnan theory, define the residual and derivative, and implement an iterative Newton–Raphson solver with configurable initial guess, tolerance and iteration limit. Track absolute and relative error and visualize concentration–pH and residual curves.

## Outcomes

The program produces numerical equilibrium estimates and convergence plots. The report emphasizes the importance of suitable initial guesses and illustrates how the method can be applied to chemical and biological equilibrium problems.

## How to run

From this project directory, with Python 3 installed:

```bash
python -m pip install numpy matplotlib
python hydrogel_newton.py
```

## Files

- [hydrogel_newton.py](./hydrogel_newton.py)
- [original-report.pdf](./original-report.pdf)

## Attribution

Sara Sharifi — K. N. Toosi University of Technology. For group work, consult the original report for co-authors and confirm publication permission.
