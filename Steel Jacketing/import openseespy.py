import openseespy.opensees as ops
import openseespy.postprocessing.ops_vis as opsv
import matplotlib.pyplot as plt
ops.wipe()
ops.model('basic', '-ndm', 3, '-ndf', 6)
A, Iz, Iy, J = 0.04, 0.0010667, 0.0002667, 0.01172
E = 25.0e6
G = 9615384.6

ops.node(1, 0., 0., 0.)
ops.node(2, 0., 0., 0.3)
ops.node(18, 0.4, 0., 0.3)
ops.node(20, 0, 0.4, 0.3)
pi = 3.14159
C_unconf = 1
C_conf = 2
R_steel = 3

# Basic parameters for materials
fc_1 = -20000  # f'c in compression for unconfined concrete
fc_2 = -20000  # f'c in compression for confined concrete
epsc = -0.002  # strain at maximum stress in compression
fu_1 = fc_1 * 0.2  # ultimate stress for unconfined concrete
fu_2 = fc_2 * 0.2  # ultimate stress for confined concrete
epsu = -0.02  # strain at ultimate stress in compression
lambda_ = 0.1  # ratio between reloading stiffness and initial stiffness in compression
ft_1 = fc_1 * -0.1  # maximum stress in tension for unconfined concrete
ft_2 = fc_2 * -0.1  # maximum stress in tension for confined concrete
Et_1 = ft_1 / 0.002  # Elastic modulus in tension for unconfined concrete
Et_2 = ft_2 / 0.002  # Elastic modulus in tension for confined concrete
fy = 415000  # fy for reinforcing steel
Es = 210000000  # E for reinforcing steel
b = 0.005  # strain hardening ratio
R0 = 20  # smoothness of the elastic-to-plastic transition
cR1 = 0.925  # smoothness of the elastic-to-plastic transition
cR2 = 0.15  # smoothness of the elastic-to-plastic transition

# Definition of Concrete02 material
# uniaxialMaterial Concrete02 $matTag $fpc $epsc0 $fpcu $epsU $lambda $ft $Ets
ops.uniaxialMaterial('Concrete02', C_unconf, fc_1, epsc, fu_1, epsu, lambda_, ft_1, Et_1)
ops.uniaxialMaterial('Concrete02', C_conf, fc_2, epsc, fu_2, epsu, lambda_, ft_2, Et_2)

# Definition of Steel02 steel
# uniaxialMaterial Steel02 $matTag $Fy $E $b $R0 $cR1 $cR2
ops.uniaxialMaterial('Steel02', R_steel, fy, Es, b, R0, cR1, cR2)

Rebar_20 = pi * 0.020 * 0.020 / 4
Rebar_16 = pi * 0.016 * 0.016 / 4  
Rebar_12 = pi * 0.012 * 0.012 / 4 
b_col = 0.25  # column base
h_col = 0.25  # column height
cover_Col = 0.02  # column cover
b_beam = 0.23  # beam base
h_beam = 0.35  # beam height
cover_Beam = 0.02 # beam cover
# # Load procedure
import FiberBuilder
Col230x230_8_20 = 1
Beam230x350=1

NI = 5
ops.geomTransf('PDelta', 1, -1, 0, 0)  # P-Delta effects included
ops.geomTransf('PDelta', 2, 0, 1, 0)
ops.geomTransf('PDelta', 3, 1, 0, 0)
FiberBuilder.BeamBuilder(Beam230x350, h_beam, b_beam, cover_Beam, C_conf, C_unconf, R_steel, 3, Rebar_16, 3, Rebar_12)
ops.element('nonlinearBeamColumn', 1, 1, 2, NI, Col230x230_8_20, 1)

ops.element('nonlinearBeamColumn', 2, 2, 18, NI, Beam230x350, 2)

ops.element('nonlinearBeamColumn', 3, 2, 20, NI, Beam230x350, 3)
fig_wi_he = 30., 20.
ele_shapes = {1: ['rect', [0.03, 0.03]],2: ['rect', [0.023, 0.0350]],3: ['rect', [0.023, 0.0350]]}
opsv.plot_extruded_shapes_3d(ele_shapes, fig_wi_he=fig_wi_he , fig_lbrt=(0.04, 0.04, 0.96, 0.96))
plt.show()
exit()