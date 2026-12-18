# Two-dimensional heat transfer simulation

**Course:** Engineering Mathematics  
**Project type:** Numerical software and embedded simulation

**Tools and techniques:** Python • NumPy • Tkinter • Matplotlib • C++ • ESP32-S3 • Wokwi

## Objective

Model and visualize transient two-dimensional heat conduction in rectangular and circular domains.

## Methodology

Implement the explicit finite difference method with selectable thermal diffusivity, initial temperature profiles, time steps and Dirichlet or Neumann boundary conditions. Build a desktop GUI and a simplified C++ implementation for an ESP32-S3 with an ILI9341 display in the Wokwi simulator.

## Outcomes

The desktop application produces animated temperature maps and center-point temperature histories. The report documents an iron test case and a 20 × 20 embedded simulation with dynamic display updates.

## Scope and limitations

The embedded implementation was tested in simulation, not on physical hardware.

## How to run

From this project directory, with Python 3 installed:

```bash
python -m pip install numpy matplotlib sympy
python heat_transfer_pde.py
```

Tkinter and a graphical desktop session are required for the GUI.

Select the material/diffusivity, initial temperature profile, boundary conditions and grid/time settings in the GUI. Respect the finite-difference stability limit reported by the solver.

The embedded version can be explored in the [original Wokwi simulation](https://wokwi.com/projects/433028121093507073); the local `sketch.ino`, `diagram.json` and `libraries.txt` are its archived source files.

## Example outputs

<p><img src="python-heat-distribution.jpg" width="46%" alt="Python heat distribution"> <img src="esp32-heat-distribution.jpg" width="46%" alt="ESP32 heat distribution"></p>

![Center temperature versus time](temperature-time.png)

## Files

- [diagram.json](./diagram.json)
- [esp32-heat-distribution.jpg](./esp32-heat-distribution.jpg)
- [heat_transfer_pde.py](./heat_transfer_pde.py)
- [libraries.txt](./libraries.txt)
- [original-report.pdf](./original-report.pdf)
- [python-heat-distribution.jpg](./python-heat-distribution.jpg)
- [sketch.ino](./sketch.ino)
- [temperature-time.png](./temperature-time.png)
- [wokwi-project.txt](./wokwi-project.txt)

## Attribution

Sara Sharifi — K. N. Toosi University of Technology. For group work, consult the original report for co-authors and confirm publication permission.
