################################################################################
# START ANALYSIS
################################################################################
from modal_noneng import *
import openseespy.opensees as ops
ops.recorder('Node', '-file', 'Gravity_Reactions.out','-time','-node', 1,5,9,13,17,21,25,29,33,37,41,45, '-dof', 3, 'reaction')
ops.timeSeries('Linear', 1)
ops.pattern('Plain', 1, 1)

# First Floor
ops.load(2,0,0,-53.6397,0,0,0)
ops.load(6,0,0,-78.1164,0,0,0)
ops.load(10,0,0,-81.8226,0,0,0)
ops.load(14,0,0,-57.3434,0,0,0)
ops.load(18,0,0,-82.0041,0,0,0)
ops.load(22,0,0,-102.6144,0,0,0)
ops.load(26,0,0,-107.3391,0,0,0)
ops.load(30,0,0,-86.7117,0,0,0)
ops.load(34,0,0,-60.2713,0,0,0)
ops.load(38,0,0,-86.1708,0,0,0)
ops.load(42,0,0,-90.2725,0,0,0)
ops.load(46,0,0,-64.3549,0,0,0)










# Second Floor
ops.load(3,0,0,-53.6397,0,0,0)
ops.load(7,0,0,-78.1164,0,0,0)
ops.load(11,0,0,-81.8226,0,0,0)
ops.load(15,0,0,-57.3434,0,0,0)
ops.load(19,0,0,-82.0041,0,0,0)
ops.load(23,0,0,-102.6144,0,0,0)
ops.load(27,0,0,-107.3391,0,0,0)
ops.load(31,0,0,-86.7117,0,0,0)
ops.load(35,0,0,-60.2713,0,0,0)
ops.load(39,0,0,-86.1708,0,0,0)
ops.load(43,0,0,-90.2725,0,0,0)
ops.load(47,0,0,-64.3549,0,0,0)








# Top Floor
ops.load(4,0,0,-32.97085,0,0,0)
ops.load(8,0,0,-50.06005,0,0,0)
ops.load(12,0,0,-52.57925,0,0,0)
ops.load(16,0,0,-35.50185,0,0,0)
ops.load(20,0,0,-52.57475,0,0,0)
ops.load(24,0,0,-73.03755,0,0,0)
ops.load(28,0,0,-76.94695,0,0,0)
ops.load(32,0,0,-56.48565,0,0,0)
ops.load(36,0,0,-37.47435,0,0,0)
ops.load(40,0,0,-56.64515,0,0,0)
ops.load(44,0,0,-59.55925,0,0,0)
ops.load(48,0,0,-40.38015,0,0,0)



                
# Constraint Handler 
ops.constraints('Transformation')
# DOF Numberer                                
ops.numberer('RCM')   
# System of Equations  
ops.system('BandGeneral') 
# Convergence Test 
ops.test('NormDispIncr',0.000001,100,0,2)   
# Solution Algorithm 
ops.algorithm('Newton') 
# Integrator
#integrator LoadControl $lambda <$numIter $minLambda $maxLambda>  
ops.integrator('LoadControl',0.1)   
# Analysis Type 
ops.analysis('Static')
# Record initial state of model 
ops.record
# Analyze model 
ops.analyze(10)  
ops.loadConst('-time', 0.0)
print("ooo  Gravity  Completed ")
