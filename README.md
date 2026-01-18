# Structural Modal, Pushover, and Retrofitted Section Analysis with Python (OpenSeesPy)

This repository contains Python scripts for performing **modal analysis**, **pushover analysis**, and **reinforced concrete rectangular section modeling with jacketing** using the OpenSeesPy framework. The workflow includes eigenvalue extraction, nonlinear static analysis with mode-shape-based lateral loading, and automated generation of jacketed fiber sections.

In addition to reinforced concrete jacketing, the project also includes analysis variations for **steel jacketing** and **CFRP strengthening**, allowing comparative evaluation of multiple retrofit strategies for seismic performance improvement.

These scripts are suitable for structural engineering, earthquake engineering, retrofit design, and nonlinear fiber modeling.

---

## Features

---

### ✔ Modal Analysis (`mode_analysis-noneng.py`)

Computes dynamic characteristics of the structural model:

- Performs eigenvalue extraction using OpenSeesPy
- Calculates:
  - Eigenvalues (λ)
  - Natural frequencies (ω = √λ)
  - Periods (T = 2π / ω)
  - Frequencies (f = ω / 2π)
- Records mode shapes for key nodes
- Outputs:
  - `modeshape1.out`
  - `ModalAnalysis_Node_EigenVectors_EigenVal.out`

---

### ✔ Pushover Analysis (`Pushover_noneng.py`)

Executes nonlinear static pushover analysis driven by modal-based lateral loading:

- Reads mode shape scaling from `modeshape1.out`
- Applies lateral forces proportional to first mode shape
- Uses displacement-controlled static analysis
- Outputs:
  - Displacement history (`DisplacementX.out`)
  - Reaction forces (`ReactionsX.out`)
- Computes:
  - Base shear curve
  - Drift ratios (%)
- Produces EC8 performance-based pushover plots:
  - Immediate Occupancy (0.5%)
  - Life Safety (1.5%)
  - Collapse Prevention (2.5%)

---

### ✔ RC Jacketed Fiber Section Generator (`conc_jacket.py`)

Generates jacketed RC fiber sections with detailed reinforcement modeling:

- Core concrete patch
- Cover concrete patches
- Internal reinforcement layers:
  - Top, bottom, and intermediate bars
- Jacket reinforcement layers
- Jacket concrete patch using expanded section dimensions
- Configurable geometry and reinforcement parameters

This fiber section can be assigned directly to nonlinear beam-column elements in OpenSees.

---

### ✔ Steel Jacketing (Extension)

The project also includes an analysis version where **steel plates** are added externally around columns/beams to:

- Increase lateral stiffness
- Enhance shear capacity
- Improve confinement
- Reduce drift demand

Steel jacketing parameters (plate thickness, width, and yield strength) are incorporated in modified fiber sections or element properties depending on the modeling approach.

---

### ✔ CFRP Strengthening (Extension)

A third retrofit configuration uses **Carbon Fiber Reinforced Polymer (CFRP)** wraps:

- Increased confinement for concrete core
- Higher shear capacity and ductility
- Enhanced flexural performance depending on configuration
- Lightweight and easy to install in real applications

CFRP strengthening is implemented through modified material models and enhanced confinement effects in the fiber section definition.

---

## Requirements

- Python 3.x  
- NumPy  
- Matplotlib  
- OpenSeesPy  
