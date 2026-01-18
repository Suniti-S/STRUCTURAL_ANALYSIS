
import openseespy.postprocessing.Get_Rendering as opsplt
import os
from modal_noneng import *
#from mode_analysis import *
import time
#PLEASE CHANGE THIS, Output file will be saved in this directory
os.chdir(r"C:\Users\lenovo\Downloads\Retrofit_noneng\Columnjacketing_noneng")
# START ANALYSIS
import Gravity_noneng
print("ooo Analysis: Pushover ooo")
start_time = time.time()
# SET RECORDERS
# Global behaviour
ops.recorder('Node', '-file', 'DisplacementX.out', '-time', '-node',4, '-dof', 1, 'disp')
ops.recorder('Node', '-file', 'ReactionsX.out', '-time', '-node',1,5,9,13,17,21,25,29,33,37,41,45, '-dof', 1, 'reaction')
with open("modeshape1.out", "r") as file:
    data = [float(value) for line in file for value in line.strip().split()]

# ANALYSIS
#pattern(’Plain’, patternTag, tsTag, ’-fact’, fact)
ops.timeSeries('Linear', 2)
ops.pattern('Plain', 2, 2)
# Apply lateral load based on first mode shape in x direction (EC8-1)
ops.load(300, data[1]/data[3], 0.0, 0.0, 0.0, 0.0, 0.0) 
ops.load(400, data[2]/data[3], 0.0, 0.0, 0.0, 0.0, 0.0)
ops.load(500, 1, 0.0, 0.0, 0.0, 0.0, 0.0)

# Define step parameters
step = 0.0001
numbersteps = 2500

# Constraint Handler
#ops.constraints('Transformation')

# DOF Numberer
ops.numberer('RCM')

# System of Equations
ops.system('BandGeneral')

# Convergence Test
ops.test('NormDispIncr', 0.0000001, 50)

# Algorithm
ops.algorithm('NewtonLineSearch', '-type', 'Bisection', '-tol', 8.0e-1, '-maxIter', 1000, '-minEta', 1.0e-1, '-maxEta', 1.0e1, 'pFlag', 1)

# Integrator
ops.integrator('DisplacementControl', 500, 1, step,10)

# Analysis Type
ops.analysis('Static')

# Record initial state of the model
ops.record()

# Analyze model
ops.analyze(numbersteps)

# Reset for the next analysis sequence
ops.wipe()

# ###########################################################
# #Graph Visulalization
# ###########################################################

import numpy as np
import matplotlib.pyplot as plt

# Define the file paths for the recorded data
reaction_file = 'ReactionsX.out'
disp_file = 'DisplacementX.out'

# Load reaction and displacement data from files
reactions_data = np.loadtxt(reaction_file, delimiter=None)  # Adjust delimiter and skiprows if needed
displacements_data = np.loadtxt(disp_file, delimiter=None)  # Adjust delimiter and skiprows if needed

# Extract data columns
time_displacements = displacements_data[:, 0]
d500 = displacements_data[:, 1]



time_reactions = reactions_data[:, 0]
r1 = reactions_data[:, 1]
r5 = reactions_data[:, 2]
r9 = reactions_data[:, 3]
r13 = reactions_data[:, 4]
r17 = reactions_data[:, 5]
r21 = reactions_data[:, 6]
r25 = reactions_data[:, 7]
r29 = reactions_data[:, 8]
r33 = reactions_data[:, 9]
r37 = reactions_data[:, 10]
r41= reactions_data[:, 11]
r45 = reactions_data[:, 12]

# Calculate the sum of reactions for each time step
sum_reactions = -(r1+r5+r9+r13+r17+r21+r25+r29+r33+r37+r41+r45)
end_time = time.time()
execution_time = end_time - start_time
print(f"Execution time: {execution_time:.2f} seconds")


# Plot the sum of reactions and average of displacements
plt.figure(figsize=(10, 6))
plt.plot(d500/z[3]*100, sum_reactions/2525.54)

performance_levels = ["Immediate Occupancy", "Life Safety", "Collapse Prevention"]
drift_ratios = [0.5, 1.5, 2.5]
plt.axvline(x=drift_ratios[0], color='r', linestyle='--', label=performance_levels[0])
plt.axvline(x=drift_ratios[1], color='b', linestyle='--', label=performance_levels[1])
plt.axvline(x=drift_ratios[2], color='brown', linestyle='--', label=performance_levels[2])

# Set labels and title


plt.xlabel('Total Drift Ratio (%) ')
plt.ylabel('Base Shear (kN)')
plt.title('Pushover Curve for Non-Engineered Building with Column Jacketing')
plt.grid(True)
plt.legend()
plt.show()
