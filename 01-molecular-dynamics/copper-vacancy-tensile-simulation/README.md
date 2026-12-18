# Vacancy-dependent mechanical behavior of nanoscale copper

**Course:** Simulation in Materials Science and Engineering  
**Project type:** Group project | molecular dynamics and literature comparison

**Tools and techniques:** LAMMPS • EAM potential • FCC copper • stress–strain analysis

## Objective

Investigate the effects of vacancy concentration and temperature on nanoscale copper, with emphasis on tensile response and defect-sensitive mechanical behavior.

## Methodology

Compare published MD studies of static and cyclic loading and vacancy-dependent nanowire yielding. Develop an FCC copper tensile simulation using LAMMPS and an embedded-atom method potential; compare simulation assumptions and stress–strain outputs, including elastic slopes and yield criteria.

## Outcomes

The report compares stress–strain curves and mechanical-property extraction across simulation configurations and published studies. It discusses the sensitivity of nanoscale response to defects, specimen size, loading and interatomic potentials.

## Scope and limitations

Group deliverables; individual contributions are not specified in the reviewed report.

## How to run

Install LAMMPS with EAM support. Place the required `cu_u3.eam` potential in the same directory as the input file (the archive does not include it). Then run:

```bash
lmp -in in.vacancy4
```

The input models 4% randomly removed atoms in the gauge region at 300 K. The archived stress–strain data and log are available below.

## Files

- [cu_stress_strain.txt](./cu_stress_strain.txt)
- [in.vacancy4](./in.vacancy4)
- [log.lammps](./log.lammps)
- [original-report.pdf](./original-report.pdf)
- [v4.fig](./v4.fig)

## Attribution

Sara Sharifi — K. N. Toosi University of Technology. For group work, consult the original report for co-authors and confirm publication permission.
