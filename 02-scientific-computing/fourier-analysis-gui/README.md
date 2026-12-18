# Fourier analysis GUI for XRD and FTIR

**Course:** Engineering Mathematics  
**Project type:** Software implementation

**Tools and techniques:** Python • Tkinter • SymPy • Matplotlib • PDFLaTeX

## Objective

Develop an interactive tool to calculate and visualize Fourier series, Fourier transforms and inverse transforms, and demonstrate their relevance to materials characterization.

## Methodology

Build a Tkinter interface for mathematical expression input, symbolic calculations with SymPy, plotting with Matplotlib and automated PDF report generation. Test synthetic FTIR-like signals and XRD-related electron-density and spatial-frequency models.

## Outcomes

The example FTIR signal produces the expected frequency peaks at 200 and 800 Hz; XRD examples illustrate atomic spacing and inverse-transform reconstruction. These are illustrative mathematical models rather than measured spectra.

## How to run

From this project directory, with Python 3 installed:

```bash
python -m pip install numpy matplotlib sympy
python fourier_gui.py
```

Tkinter and a graphical desktop session are required for the GUI.

For PDF export, install a LaTeX distribution that provides `pdflatex` on your PATH. Choose the Fourier operation and input the expression using the variable indicated by the interface.

## Files

- [fourier_gui.py](./fourier_gui.py)
- [ftir-example.pdf](./ftir-example.pdf)
- [original-report.pdf](./original-report.pdf)
- [xrd-example-1.pdf](./xrd-example-1.pdf)
- [xrd-example-2.pdf](./xrd-example-2.pdf)

## Attribution

Sara Sharifi — K. N. Toosi University of Technology. For group work, consult the original report for co-authors and confirm publication permission.
