#6-storey RC Frame
# kN, m, s
 
import openseespy.opensees as op
import vfo.vfo as vfo
import os
import numpy as np
import matplotlib.pyplot as plt
import time
import scipy as scp



op.wipe()


print('Model generation started...')

direc = './ResultsS6'

if(os.path.exists(direc)==False):
    os.mkdir(direc)

for gm in range(100,150):
    
    op.model('basic', '-ndm', 2, '-ndf', 3) 


    # 1st step: Node definition with Node Command
    # Define mass

    Stmass = 1008/9.805   # kNs2/m  
    nmassI = Stmass/4
    nmassE = nmassI/2

    op.node(1,  0.0,  0.0)    #constraint
    op.node(2,  0.0,  3.0)    #rigid
    op.node(3,  0.0,  3.3)    # spring
    op.node(4,  0.0,  3.3, '-mass', nmassE, nmassE, 0)    # mass
    op.node(5,  0.0,  3.3)    # spring
    op.node(6,  0.0,  3.6)    #rigid
    op.node(7,  0.0,  6.3)    #rigid
    op.node(8,  0.0,  6.6)    # spring
    op.node(9,  0.0,  6.6, '-mass', nmassE, nmassE, 0)    # mass
    op.node(10, 0.0,  6.6)    # spring
    op.node(11, 0.0,  6.9)    # rigid
    op.node(12, 0.0,  9.6)    # rigid
    op.node(13, 0.0,  9.9)    # spring
    op.node(14, 0.0,  9.9, '-mass', nmassE, nmassE, 0)    # mass
    op.node(15, 0.0,  9.9)    # spring
    op.node(16, 0.0,  10.2)    # rigid
    op.node(17, 0.0,  12.9)    # rigid
    op.node(18, 0.0,  13.2)    # spring
    op.node(19, 0.0,  13.2, '-mass', nmassE, nmassE, 0)    # mass 
    op.node(20, 0.0,  13.2)    # spring
    op.node(21, 0.0,  13.5)    # rigid
    op.node(22, 0.0,  16.2)    # rigid
    op.node(23, 0.0,  16.5)    # spring
    op.node(24, 0.0,  16.5, '-mass', nmassE, nmassE, 0)    # mass
    op.node(25, 0.0,  16.5)    # spring
    op.node(26, 0.0,  16.8)    # rigid
    op.node(27, 0.0,  19.5)    # rigid
    op.node(28, 0.0,  19.8)    # spring
    op.node(29, 0.0,  19.8, '-mass', nmassE, nmassE, 0)    # mass - end of nodes column x = 0.0 


    op.node(30,  5.5,  0.0)    #constraint
    op.node(31,  5.5,  3.0)    #rigid
    op.node(32,  5.5,  3.3)    # spring
    op.node(33,  5.5,  3.3, '-mass', nmassI, nmassI, 0)    # mass
    op.node(34,  5.5,  3.3)    # spring
    op.node(35,  5.5,  3.6)    #rigid
    op.node(36,  5.5,  6.3)    #rigid
    op.node(37,  5.5,  6.6)    # spring
    op.node(38,  5.5,  6.6, '-mass', nmassI, nmassI, 0)    # mass
    op.node(39, 5.5,  6.6)    # spring
    op.node(40, 5.5,  6.9)    # rigid
    op.node(41, 5.5,  9.6)    # rigid
    op.node(42, 5.5,  9.9)    # spring
    op.node(43, 5.5,  9.9, '-mass', nmassI, nmassI, 0)    # mass
    op.node(44, 5.5,  9.9)    # spring
    op.node(45, 5.5,  10.2)    # rigid
    op.node(46, 5.5,  12.9)    # rigid
    op.node(47, 5.5,  13.2)    # spring
    op.node(48, 5.5,  13.2, '-mass', nmassI, nmassI, 0)    # mass 
    op.node(49, 5.5,  13.2)    # spring
    op.node(50, 5.5,  13.5)    # rigid
    op.node(51, 5.5,  16.2)    # rigid
    op.node(52, 5.5,  16.5)    # spring
    op.node(53, 5.5,  16.5, '-mass', nmassI, nmassI, 0)    # mass
    op.node(54, 5.5,  16.5)    # spring
    op.node(55, 5.5,  16.8)    # rigid
    op.node(56, 5.5,  19.5)    # rigid
    op.node(57, 5.5,  19.8)    # spring
    op.node(58, 5.5,  19.8, '-mass', nmassI, nmassI, 0)    # mass - end of nodes column x = 5.5 


    op.node(59,  11.0,  0.0)    #constraint
    op.node(60,  11.0,  3.0)    #rigid
    op.node(61,  11.0,  3.3)    # spring
    op.node(62,  11.0,  3.3, '-mass', nmassI, nmassI, 0)    # mass
    op.node(63,  11.0,  3.3)    # spring
    op.node(64,  11.0,  3.6)    #rigid
    op.node(65,  11.0,  6.3)    #rigid
    op.node(66,  11.0,  6.6)    # spring
    op.node(67,  11.0,  6.6, '-mass', nmassI, nmassI, 0)    # mass
    op.node(68, 11.0,  6.6)    # spring
    op.node(69, 11.0,  6.9)    # rigid
    op.node(70, 11.0,  9.6)    # rigid
    op.node(71, 11.0,  9.9)    # spring
    op.node(72, 11.0,  9.9, '-mass', nmassI, nmassI, 0)    # mass
    op.node(73, 11.0,  9.9)    # spring
    op.node(74, 11.0,  10.2)    # rigid
    op.node(75, 11.0,  12.9)    # rigid
    op.node(76, 11.0,  13.2)    # spring
    op.node(77, 11.0,  13.2, '-mass', nmassI, nmassI, 0)    # mass 
    op.node(78, 11.0,  13.2)    # spring
    op.node(79, 11.0,  13.5)    # rigid
    op.node(80, 11.0,  16.2)    # rigid
    op.node(81, 11.0,  16.5)    # spring
    op.node(82, 11.0,  16.5, '-mass', nmassI, nmassI, 0)    # mass
    op.node(83, 11.0,  16.5)    # spring
    op.node(84, 11.0,  16.8)    # rigid
    op.node(85, 11.0,  19.5)    # rigid
    op.node(86, 11.0,  19.8)    # spring
    op.node(87, 11.0,  19.8, '-mass', nmassI, nmassI, 0)    # mass - end of nodes column x = 11.0 


    op.node(88,  16.5,  0.0)    #constraint
    op.node(89,  16.5,  3.0)    #rigid
    op.node(90,  16.5,  3.3)    # spring
    op.node(91,  16.5,  3.3, '-mass', nmassI, nmassI, 0)    # mass
    op.node(92,  16.5,  3.3)    # spring
    op.node(93,  16.5,  3.6)    #rigid
    op.node(94,  16.5,  6.3)    #rigid
    op.node(95,  16.5,  6.6)    # spring
    op.node(96,  16.5,  6.6, '-mass', nmassI, nmassI, 0)    # mass
    op.node(97, 16.5,  6.6)    # spring
    op.node(98, 16.5,  6.9)    # rigid
    op.node(99, 16.5,  9.6)    # rigid
    op.node(100, 16.5,  9.9)    # spring
    op.node(101, 16.5,  9.9, '-mass', nmassI, nmassI, 0)    # mass
    op.node(102, 16.5,  9.9)    # spring
    op.node(103, 16.5,  10.2)    # rigid
    op.node(104, 16.5,  12.9)    # rigid
    op.node(105, 16.5,  13.2)    # spring
    op.node(106, 16.5,  13.2, '-mass', nmassI, nmassI, 0)    # mass 
    op.node(107, 16.5,  13.2)    # spring
    op.node(108, 16.5,  13.5)    # rigid
    op.node(109, 16.5,  16.2)    # rigid
    op.node(110, 16.5,  16.5)    # spring
    op.node(111, 16.5,  16.5, '-mass', nmassI, nmassI, 0)    # mass
    op.node(112, 16.5,  16.5)    # spring
    op.node(113, 16.5,  16.8)    # rigid
    op.node(114, 16.5,  19.5)    # rigid
    op.node(115, 16.5,  19.8)    # spring
    op.node(116, 16.5,  19.8, '-mass', nmassI, nmassI, 0)    # mass - end of nodes column x = 16.5 


    op.node(117,  22.0,  0.0)    #constraint
    op.node(118,  22.0,  3.0)    #rigid
    op.node(119,  22.0,  3.3)    # spring
    op.node(120,  22.0,  3.3, '-mass', nmassE, nmassE, 0)    # mass
    op.node(121,  22.0,  3.3)    # spring
    op.node(122,  22.0,  3.6)    #rigid
    op.node(123,  22.0,  6.3)    #rigid
    op.node(124,  22.0,  6.6)    # spring
    op.node(125,  22.0,  6.6, '-mass', nmassE, nmassE, 0)    # mass
    op.node(126, 22.0,  6.6)    # spring
    op.node(127, 22.0,  6.9)    # rigid
    op.node(128, 22.0,  9.6)    # rigid
    op.node(129, 22.0,  9.9)    # spring
    op.node(130, 22.0,  9.9, '-mass', nmassE, nmassE, 0)    # mass
    op.node(131, 22.0,  9.9)    # spring
    op.node(132, 22.0,  10.2)    # rigid
    op.node(133, 22.0,  12.9)    # rigid
    op.node(134, 22.0,  13.2)    # spring
    op.node(135, 22.0,  13.2, '-mass', nmassE, nmassE, 0)    # mass 
    op.node(136, 22.0,  13.2)    # spring
    op.node(137, 22.0,  13.5)    # rigid
    op.node(138, 22.0,  16.2)    # rigid
    op.node(139, 22.0,  16.5)    # spring
    op.node(140, 22.0,  16.5, '-mass', nmassE, nmassE, 0)    # mass
    op.node(141, 22.0,  16.5)    # spring
    op.node(142, 22.0,  16.8)    # rigid
    op.node(143, 22.0,  19.5)    # rigid
    op.node(144, 22.0,  19.8)    # spring
    op.node(145, 22.0,  19.8, '-mass', nmassE, nmassE, 0)    # mass - end of nodes column x = 22.0 

    # Beams 1st floor
    op.node(146,  0.3,  3.3)  
    op.node(147,  5.2,  3.3)
    op.node(148,  5.8,  3.3)
    op.node(149,  10.7, 3.3)
    op.node(150, 11.3, 3.3)
    op.node(151, 16.2, 3.3)
    op.node(152, 16.8, 3.3)
    op.node(153, 21.7, 3.3)

    #Beams 2nd floor
    op.node(154, 0.3,  6.6)
    op.node(155, 5.2,  6.6)
    op.node(156, 5.8,  6.6)
    op.node(157, 10.7, 6.6)
    op.node(158, 11.3, 6.6)
    op.node(159, 16.2, 6.6)
    op.node(160, 16.8, 6.6)
    op.node(161, 21.7, 6.6)

    #Beams 3rd floor
    op.node(162, 0.3,  9.9)
    op.node(163, 5.2,  9.9)
    op.node(164, 5.8,  9.9)
    op.node(165, 10.7, 9.9)
    op.node(166, 11.3, 9.9)
    op.node(167, 16.2, 9.9)
    op.node(168, 16.8, 9.9)
    op.node(169, 21.7, 9.9)

    #Beams 4th floor
    op.node(170, 0.3,  13.2)
    op.node(171, 5.2,  13.2)
    op.node(172, 5.8,  13.2)
    op.node(173, 10.7, 13.2)
    op.node(174, 11.3, 13.2)
    op.node(175, 16.2, 13.2)
    op.node(176, 16.8, 13.2)
    op.node(177, 21.7, 13.2)

    #Beams 5th floor
    op.node(178, 0.3,  16.5)
    op.node(179, 5.2,  16.5)
    op.node(180, 5.8,  16.5)
    op.node(181, 10.7, 16.5)
    op.node(182, 11.3, 16.5)
    op.node(183, 16.2, 16.5)
    op.node(184, 16.8, 16.5)
    op.node(185, 21.7, 16.5)

    #Beams 6th floor
    op.node(186, 0.3,  19.8)
    op.node(187, 5.2,  19.8)
    op.node(188, 5.8,  19.8)
    op.node(189, 10.7, 19.8)
    op.node(190, 11.3, 19.8)
    op.node(191, 16.2, 19.8)
    op.node(192, 16.8, 19.8)
    op.node(193, 21.7, 19.8)

    # 2nd step: Boundary Conditions

    op.fix(1,    1,	1,	1) 
    op.fix(30,   1,	1,	1) 
    op.fix(59,   1,	1,	1) 
    op.fix(88,   1,	1,	1) 
    op.fix(117,  1,	1,	1) 

    # 3rd step: Constraints
    #Rigid Diaphragm


    op.equalDOF(4, 33,	1)
    op.equalDOF(4, 62,	1)
    op.equalDOF(4, 91,	1)
    op.equalDOF(4, 120,	1)

    op.equalDOF(9, 38,	1)
    op.equalDOF(9, 67,	1)
    op.equalDOF(9, 96,	1)
    op.equalDOF(9, 125,	1)

    op.equalDOF(14, 43,	1)
    op.equalDOF(14, 72,	1)
    op.equalDOF(14, 101, 1)
    op.equalDOF(14, 130, 1)

    op.equalDOF(19, 48,	1)
    op.equalDOF(19, 77,	1)
    op.equalDOF(19, 106, 1)
    op.equalDOF(19, 135, 1)

    op.equalDOF(24, 53,	1)
    op.equalDOF(24, 82,	1)
    op.equalDOF(24, 111, 1)
    op.equalDOF(24, 140, 1)

    op.equalDOF(29, 58,	1)
    op.equalDOF(29, 87,	1)
    op.equalDOF(29, 116, 1)
    op.equalDOF(29, 145, 1)

    # 4th step: Definition Material Hysteretic Behavior

    ## colA6 & colE6
    matID1 = 1
    op.uniaxialMaterial('Pinching4', matID1, 89.96, 0.0003332, 1138.79, 0.0088594, 1148.57, 0.081301, 11.39, 0.1906987, -89.96, -0.0003332, -1138.79, -0.0088594, -1148.57, -0.081301, -11.39, -0.1906987, 
                        0.4, 0.999999, 0.0, 0.4, 0.999999, 0.0, 0.07, 0.05, 0.0, 0.0, 0.99, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 10.0, 'energy')
                        
    ## colB6, colC6, colD6
    matID2 = 2
    op.uniaxialMaterial('Pinching4', matID2, 90.05, 0.0003335, 1151.49, 0.0088594, 1161.19, 0.0807052, 11.51, 0.1909653, -90.05, -0.0003335, -1151.49, -0.0088594, -1161.19, -0.0807052, -11.51, -0.1909653, 
                        0.4, 0.999999, 0.0, 0.4, 0.999999, 0.0, 0.07, 0.05, 0.0, 0.0, 0.99, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 10.0, 'energy')

    ## colA5 & colE5
    matID3 = 3
    op.uniaxialMaterial('Pinching4', matID3, 90.05, 0.0003335, 1151.49, 0.0088594, 1161.19, 0.0807052, 11.51, 0.1909653, -90.05, -0.0003335, -1151.49, -0.0088594, -1161.19, -0.0807052, -11.51, -0.1909653, 
                        0.4, 0.999999, 0.0, 0.4, 0.999999, 0.0, 0.07, 0.05, 0.0, 0.0, 0.99, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 10.0, 'energy')
                        
    ## colB5, colC5, colD5
    matID4 = 4
    op.uniaxialMaterial('Pinching4', matID4, 89.97, 0.0003332, 1185.31, 0.0088847, 1195.05, 0.0810134, 11.85, 0.191286, -89.97, -0.0003332, -1185.31, -0.0088847, -1195.05, -0.0810134, -11.85, -0.191286, 
                        0.4, 0.999999, 0.0, 0.4, 0.999999, 0.0, 0.07, 0.05, 0.0, 0.0, 0.99, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 10.0, 'energy')
                        
    ## colA4 & colE4
    matID5 = 5
    op.uniaxialMaterial('Pinching4', matID5, 90.03, 0.0003334, 1161.66, 0.0087638, 1170.39, 0.0734519, 11.62, 0.1907972, -90.03, -0.0003334, -1161.66, -0.0087638, -1170.39, -0.0734519, -11.62, -0.1907972, 
                         0.4, 0.999999, 0.0, 0.4, 0.999999, 0.0, 0.07, 0.05, 0.0, 0.0, 0.99, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 10.0, 'energy')
                        
    ## colB4, colC4, colD4
    matID6 = 6
    op.uniaxialMaterial('Pinching4', matID6, 89.98, 0.0003333, 1217.65, 0.0082977, 1226.73, 0.0755463, 12.18, 0.1908552, -89.98, -0.0003333, -1217.65, -0.0082977, -1226.73, -0.0755463, -12.18, -0.1908552, 
                        0.4, 0.999999, 0.0, 0.4, 0.999999, 0.0, 0.07, 0.05, 0.0, 0.0, 0.99, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 10.0, 'energy')

    ## colA3 & colE3
    matID7 = 7
    op.uniaxialMaterial('Pinching4', matID7, 90.02, 0.0003334, 821.38, 0.0086246, 840.51, 0.1503276, 8.21, 0.2365736, -89.97, -0.0003332, -820.91, -0.0086045, -840.0, -0.1499769, -8.21, -0.2360216, 
                        0.4, 0.999999, 0.0, 0.4, 0.999999, 0.0, 0.07, 0.05, 0.0, 0.0, 0.99, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 10.0, 'energy')
                        
    ## colB3, colC3, colD3
    matID8 = 8
    op.uniaxialMaterial('Pinching4', matID8, 89.96, 0.0003332, 1002.95, 0.0087031, 1020.83, 0.141176, 10.03, 0.2282067, -89.96, -0.0003332, -1001.73, -0.0086672, -1019.54, -0.1405939, -10.02, -0.2272657, 
                        0.4, 0.999999, 0.0, 0.4, 0.999999, 0.0, 0.07, 0.05, 0.0, 0.0, 0.99, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 10.0, 'energy')
                        
    ## colA2 & colE2
    matID9 = 9
    op.uniaxialMaterial('Pinching4', matID9, 89.98, 0.0003333, 841.75, 0.0085856, 860.58, 0.1480597, 8.42, 0.2339153, -89.99, -0.0003333, -842.59, -0.0085972, -861.44, -0.1482602, -8.43, -0.2342321, 
                        0.4, 0.999999, 0.0, 0.4, 0.999999, 0.0, 0.07, 0.05, 0.0, 0.0, 0.99, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 10.0, 'energy')
                        
    ## colB2, colC2, colD2
    matID10 = 10
    op.uniaxialMaterial('Pinching4', matID10, 90.04, 0.0003335, 1034.96, 0.0086483, 1052.23, 0.1365443, 10.35, 0.2230271, -90.04, -0.0003335, -1033.8, -0.008744, -1051.26, -0.138055, -10.34, -0.2254947, 
                        0.4, 0.999999, 0.0, 0.4, 0.999999, 0.0, 0.07, 0.05, 0.0, 0.0, 0.99, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 10.0, 'energy')

    ## colA1 & colE1
    matID11 = 11
    op.uniaxialMaterial('Pinching4', matID11, 90.01, 0.0003334, 856.46, 0.0086094, 875.52, 0.1498173, 8.56, 0.2359117, -89.97, -0.0003332, -857.64, -0.0086274, -876.74, -0.150129, -8.58, -0.2364026, 
                        0.4, 0.999999, 0.0, 0.4, 0.999999, 0.0, 0.07, 0.05, 0.0, 0.0, 0.99, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 10.0, 'energy')
                        
    ## colB1, colC1, colD1
    matID12 = 12
    op.uniaxialMaterial('Pinching4', matID12, 90.0, 0.0003333, 1061.3, 0.0086897, 1078.44, 0.1356851, 10.61, 0.222582, -89.95, -0.0003331, -1064.46, -0.0089043, -1082.03, -0.1390359, -10.64, -0.2280786, 
                        0.4, 0.999999, 0.0, 0.4, 0.999999, 0.0, 0.07, 0.05, 0.0, 0.0, 0.99, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 10.0, 'energy')

    ## beams, stories 4, 5 & 6
    matID13 = 13
    op.uniaxialMaterial('Pinching4', matID13, 45.0, 0.0003333, 243.48, 0.0048364, 253.15, 0.1480626, 2.43, 0.3977545, -45.01, -0.0003334, -316.53, -0.0049655, -326.46, -0.1520155, -3.17, -0.4083736, 
                        0.4, 0.999999, 0.0, 0.4, 0.999999, 0.0, 0.07, 0.05, 0.0, 0.0, 0.99, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 10.0, 'energy')
             
    ## beams, stories 1, 2 & 3
    matID14 = 14
    op.uniaxialMaterial('Pinching4', matID14, 45.01, 0.0003334, 373.23, 0.004792, 382.07, 0.13571, 3.73, 0.3608545, -44.98, -0.0003332, -485.19, -0.0048296, -494.1, -0.1367765, -4.85, -0.3636903, 
                        0.4, 0.999999, 0.0, 0.4, 0.999999, 0.0, 0.07, 0.05, 0.0, 0.0, 0.99, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 10.0, 'energy')
                        
    ## jointA6 & jointE6
    matID15 = 15
    op.uniaxialMaterial('HystereticSM', matID15, 623.31, 0.0002, 760.4, 0.0050022, 760.56, 0.0100045, 7.6, 0.0400179, -623.31, -0.0002, -760.4, -0.0050022, -760.56, -0.0100045, -7.6, -0.0400179, 
                        0.5, 0.20493, 0.0, 0.0, 0.5)

    ## jointB6, jointC6, jointD6
    matID16 = 16
    op.uniaxialMaterial('HystereticSM', matID16, 679.72, 0.0003, 1354.23, 0.0074996, 1354.4, 0.0149991, 13.54, 0.0399727, -679.72, -0.0003, -1354.23, -0.0074996, -1354.4, -0.0149991, -13.54, -0.0399727, 
                        0.5, 0.12548, 0.0, 0.0, 0.5)
                                        
    ## jointA5 & jointE5
    matID17 = 17
    op.uniaxialMaterial('HystereticSM', matID17, 268.48, 0.0002, 321.94, 0.0049979, 322.01, 0.0099958, 3.22, 0.0399833, -268.48, -0.0002, -321.94, -0.0049979, -322.01, -0.0099958, -3.22, -0.0399833, 
                        0.5, 0.20849, 0.0, 0.0, 0.5)

    ## jointB5, jointC5, jointD5
    matID18 = 18
    op.uniaxialMaterial('HystereticSM', matID18, 308.24, 0.0003, 573.35, 0.007501, 573.43, 0.015002, 5.73, 0.0399803, -308.24, -0.0003, -573.35, -0.007501, -573.43, -0.015002, -5.73, -0.0399803, 
                        0.5, 0.13441, 0.0, 0.0, 0.5)
                        
    ## jointA4 & jointE4
    matID19 = 19
    op.uniaxialMaterial('HystereticSM', matID19, 289.05, 0.0002, 342.17, 0.0049985, 342.24, 0.0099969, 3.42, 0.0399877, -289.05, -0.0002, -342.17, -0.0049985, -342.24, -0.0099969, -3.42, -0.0399877, 
                        0.5, 0.21119, 0.0, 0.0, 0.5)

    ## jointB4, jointC4, jointD4
    matID20 = 20
    op.uniaxialMaterial('HystereticSM', matID20, 343.44, 0.0003, 609.38, 0.0075009, 609.47, 0.0150018, 6.09, 0.0399798, -343.44, -0.0003, -609.38, -0.0075009, -609.47, -0.0150018, -6.09, -0.0399798, 
                        0.5, 0.1409, 0.0, 0.0, 0.5)
                                   
    ## jointA3 & jointE3
    matID21 = 21
    op.uniaxialMaterial('HystereticSM', matID21, 306.94, 0.0002, 359.73, 0.0049979, 359.81, 0.0099958, 3.6, 0.0399831, -306.94, -0.0002, -359.73, -0.0049979, -359.81, -0.0099958, -3.6, -0.0399831, 
                         0.5, 0.21331, 0.0, 0.0, 0.5)

    ## jointB3, jointC3, jointD3
    matID22 = 22
    op.uniaxialMaterial('HystereticSM', matID22, 373.75, 0.0003, 640.66, 0.0074989, 640.75, 0.0149978, 6.41, 0.0399691, -373.75, -0.0003, -640.66, -0.0074989, -640.75, -0.0149978, -6.41, -0.0399691, 
                        0.5, 0.14585, 0.0, 0.0, 0.5)
                              
    ## jointA2 & jointE2
    matID23 = 23
    op.uniaxialMaterial('HystereticSM', matID23, 324.93, 0.0002, 377.79, 0.0049993, 377.87, 0.0099985, 3.78, 0.0399941, -324.93, -0.0002, -377.79, -0.0049993, -377.87, -0.0099985, -3.78, -0.0399941, 
                        0.5, 0.21502, 0.0, 0.0, 0.5)

    ## jointB2, jointC2, jointD2
    matID24 = 24
    op.uniaxialMaterial('HystereticSM', matID24, 403.02, 0.0003, 672.82, 0.0075009, 672.92, 0.0150017, 6.73, 0.0399796, -403.02, -0.0003, -672.82, -0.0075009, -672.92, -0.0150017, -6.73, -0.0399796, 
                         0.5, 0.14975, 0.0, 0.0, 0.5)

    ## jointA1 & jointE1
    matID25 = 25
    op.uniaxialMaterial('HystereticSM', matID25, 341.98, 0.0002, 395.03, 0.0050029, 395.12, 0.0100059, 3.95, 0.0400235, -341.98, -0.0002, -395.03, -0.0050029, -395.12, -0.0100059, -3.95, -0.0400235, 
                        0.5, 0.21643, 0.0, 0.0, 0.5)
                    
    ## jointB1, jointC1, jointD1
    matID26 = 26
    op.uniaxialMaterial('HystereticSM', matID26, 430.31, 0.0003, 703.52, 0.0075013, 703.63, 0.0150026, 7.04, 0.039982, -430.31, -0.0003, -703.52, -0.0075013, -703.63, -0.0150026, -7.04, -0.039982, 
                        0.5, 0.15291, 0.0, 0.0, 0.5)
      
                        
    matIDR = 100
    op.uniaxialMaterial('Elastic', matIDR, 1e12) 


    #5th step: Definition of Element Sections
    # Plastic Hinge Sections
    ## colA6 & colE6                   
    secID1 = 1
    op.section('Uniaxial', secID1, matID1, 'Mz')

    ## colB6, colC6, colD6                  
    secID2 = 2
    op.section('Uniaxial', secID2, matID2, 'Mz')

    ## colA5 & colE5                   
    secID3 = 3
    op.section('Uniaxial', secID3, matID3, 'Mz')

    ## colB5, colC5, colD5                  
    secID4 = 4
    op.section('Uniaxial', secID4, matID4, 'Mz')  
                      
    ## colA4 & colE4                   
    secID5 = 5
    op.section('Uniaxial', secID5, matID5, 'Mz')

    ## colB4, colC4, colD4                  
    secID6 = 6
    op.section('Uniaxial', secID6, matID6, 'Mz')

    ## colA3 & colE3                   
    secID7 = 7
    op.section('Uniaxial', secID7, matID7, 'Mz')

    ## colB3, colC3, colD3                  
    secID8 = 8
    op.section('Uniaxial', secID8, matID8, 'Mz')  
                     
    ## colA2 & colE2                   
    secID9 = 9
    op.section('Uniaxial', secID9, matID9, 'Mz')

    ## colB2, colC2, colD2                  
    secID10 = 10
    op.section('Uniaxial', secID10, matID10, 'Mz')

    ## colA1 & colE1                   
    secID11 = 11
    op.section('Uniaxial', secID11, matID11, 'Mz')

    ## colB1, colC1, colD1                  
    secID12 = 12
    op.section('Uniaxial', secID12, matID12, 'Mz')




    ## beams, stories 4, 5, & 6                   
    secID13 = 13
    op.section('Uniaxial', secID13, matID13, 'Mz')

    ## beams, stories 1, 2, & 3                   
    secID14 = 14
    op.section('Uniaxial', secID14, matID14, 'Mz')


    #Elastic Sections
    # Columns
    secID15 = 15 
    op.section('Elastic', secID15, 25000000.0, 0.36, 0.0108)
    #Beams
    secID16 = 16
    op.section('Elastic', secID16, 25000000.0, 0.18, 0.0054)

    # 6th step: Geometric transformation
    geotraf1 = 1
    op.geomTransf('Linear', geotraf1)


    #7th step Definition of Elements
    #Beams 1,2,3
    intTag1 = 1
    op.beamIntegration('HingeRadau', intTag1, secID14, 0.279, secID14, 0.279, secID16)
    #Beams 4,5,6
    intTag2 = 2
    op.beamIntegration('HingeRadau', intTag2, secID13, 0.2526, secID13, 0.2526, secID16)

    #Columns A1 & E1
    intTag3 = 3
    op.beamIntegration('HingeRadau', intTag3, secID11, 0.495, secID11, 0.495, secID15)

    #Columns A2 & E2
    intTag4 = 4
    op.beamIntegration('HingeRadau', intTag4, secID9, 0.495, secID9, 0.495, secID15)

    #Columns A3 & E3
    intTag5 = 5
    op.beamIntegration('HingeRadau', intTag5, secID7, 0.495, secID7, 0.495, secID15)

    #Columns A4 & E4
    intTag6 = 6
    op.beamIntegration('HingeRadau', intTag6, secID5, 0.5544, secID5, 0.5544, secID15)

    #Columns A5 & E5
    intTag7 = 7
    op.beamIntegration('HingeRadau', intTag7, secID3, 0.5544, secID3, 0.5544, secID15)

    #Columns A6 & E6
    intTag8 = 8
    op.beamIntegration('HingeRadau', intTag8, secID14, 0.5544, secID14, 0.5544, secID15)

    #Columns B1, C1, D1 
    intTag9 = 9
    op.beamIntegration('HingeRadau', intTag9, secID12, 0.495, secID12, 0.495, secID15)

    #Columns B2, C2, D2 
    intTag10 = 10
    op.beamIntegration('HingeRadau', intTag10, secID10, 0.495, secID10, 0.495, secID15)

    #Columns B3, C3, D3 
    intTag11 = 11
    op.beamIntegration('HingeRadau', intTag11, secID8, 0.495, secID8, 0.495, secID15)

    #Columns B4, C4, D4 
    intTag12 = 12
    op.beamIntegration('HingeRadau', intTag12, secID6, 0.5544, secID6, 0.5544, secID15)

    #Columns B5, C5, D5 
    intTag13 = 13
    op.beamIntegration('HingeRadau', intTag13, secID4, 0.5544, secID4, 0.5544, secID15)

    #Columns B6, C6, D6 
    intTag14 = 14
    op.beamIntegration('HingeRadau', intTag14, secID2, 0.5544, secID2, 0.5544, secID15)


    #Columns
    Ar = 0.36*10000
    Ir = 0.0108*10000
    op.element('forceBeamColumn', 1, 1, 2, geotraf1, intTag3, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 2, 2, 3 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('zeroLength', 3, 3, 4, '-mat', matIDR, matIDR, matID25, '-dir', 1, 2, 3) #Joint
    op.element('zeroLength', 4, 4, 5, '-mat', matIDR, matIDR, matID25, '-dir', 1, 2, 3) #Joint
    op.element('elasticBeamColumn', 5, 5, 6 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('forceBeamColumn', 6, 6, 7, geotraf1, intTag4, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 7, 7, 8 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('zeroLength', 8, 8, 9, '-mat', matIDR, matIDR, matID23, '-dir', 1, 2, 3) #Joint
    op.element('zeroLength', 9, 9, 10, '-mat', matIDR, matIDR, matID23, '-dir', 1, 2, 3) #Joint
    op.element('elasticBeamColumn', 10, 10, 11 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('forceBeamColumn', 11, 11, 12, geotraf1, intTag5, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 12, 12, 13 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('zeroLength', 13, 13, 14, '-mat', matIDR, matIDR, matID21, '-dir', 1, 2, 3) #Joint
    op.element('zeroLength', 14, 14, 15, '-mat', matIDR, matIDR, matID21, '-dir', 1, 2, 3) #Joint
    op.element('elasticBeamColumn', 15, 15, 16 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('forceBeamColumn', 16, 16, 17, geotraf1, intTag6, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 17, 17, 18 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('zeroLength', 18, 18, 19, '-mat', matIDR, matIDR, matID19, '-dir', 1, 2, 3) #Joint
    op.element('zeroLength', 19, 19, 20, '-mat', matIDR, matIDR, matID19, '-dir', 1, 2, 3) #Joint
    op.element('elasticBeamColumn', 20, 20, 21 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('forceBeamColumn', 21, 21, 22, geotraf1, intTag7, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 22, 22, 23 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('zeroLength', 23, 23, 24, '-mat', matIDR, matIDR, matID17, '-dir', 1, 2, 3) #Joint
    op.element('zeroLength', 24, 24, 25, '-mat', matIDR, matIDR, matID17, '-dir', 1, 2, 3) #Joint
    op.element('elasticBeamColumn', 25, 25, 26 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('forceBeamColumn', 26, 26, 27, geotraf1, intTag8, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 27, 27, 28 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('zeroLength', 28, 28, 29, '-mat', matIDR, matIDR, matID15, '-dir', 1, 2, 3) #Joint


    op.element('forceBeamColumn', 29, 30, 31, geotraf1, intTag9, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 30, 31, 32 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('zeroLength', 31, 32, 33, '-mat', matIDR, matIDR, matID26, '-dir', 1, 2, 3) #Joint
    op.element('zeroLength', 32, 33, 34, '-mat', matIDR, matIDR, matID26, '-dir', 1, 2, 3) #Joint
    op.element('elasticBeamColumn', 33, 34, 35 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('forceBeamColumn', 34, 35, 36, geotraf1, intTag10, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 35, 36, 37 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('zeroLength', 36, 37, 38, '-mat', matIDR, matIDR, matID24, '-dir', 1, 2, 3) #Joint
    op.element('zeroLength', 37, 38, 39, '-mat', matIDR, matIDR, matID24, '-dir', 1, 2, 3) #Joint
    op.element('elasticBeamColumn', 38, 39, 40 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('forceBeamColumn', 39, 40, 41, geotraf1, intTag11, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 40, 41, 42 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('zeroLength', 41, 42, 43, '-mat', matIDR, matIDR, matID22, '-dir', 1, 2, 3) #Joint
    op.element('zeroLength', 42, 43, 44, '-mat', matIDR, matIDR, matID22, '-dir', 1, 2, 3) #Joint
    op.element('elasticBeamColumn', 43, 44, 45 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('forceBeamColumn', 44, 45, 46, geotraf1, intTag12, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 45, 46, 47 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('zeroLength', 46, 47, 48, '-mat', matIDR, matIDR, matID20, '-dir', 1, 2, 3) #Joint
    op.element('zeroLength', 47, 48, 49, '-mat', matIDR, matIDR, matID20, '-dir', 1, 2, 3) #Joint
    op.element('elasticBeamColumn', 48, 49, 50 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('forceBeamColumn', 49, 50, 51, geotraf1, intTag13, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 50, 51, 52 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('zeroLength', 51, 52, 53, '-mat', matIDR, matIDR, matID18, '-dir', 1, 2, 3) #Joint
    op.element('zeroLength', 52, 53, 54, '-mat', matIDR, matIDR, matID18, '-dir', 1, 2, 3) #Joint
    op.element('elasticBeamColumn', 53, 54, 55 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('forceBeamColumn', 54, 55, 56, geotraf1, intTag14, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 55, 56, 57 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('zeroLength', 56, 57, 58, '-mat', matIDR, matIDR, matID16, '-dir', 1, 2, 3) #Joint


    op.element('forceBeamColumn', 57, 59, 60, geotraf1, intTag9, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 58, 60, 61 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('zeroLength', 59, 61, 62, '-mat', matIDR, matIDR, matID26, '-dir', 1, 2, 3) #Joint
    op.element('zeroLength', 60, 62, 63, '-mat', matIDR, matIDR, matID26, '-dir', 1, 2, 3) #Joint
    op.element('elasticBeamColumn', 61, 63, 64 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('forceBeamColumn', 62, 64, 65, geotraf1, intTag10, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 63, 65, 66 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('zeroLength', 64, 66, 67, '-mat', matIDR, matIDR, matID24, '-dir', 1, 2, 3) #Joint
    op.element('zeroLength', 65, 67, 68, '-mat', matIDR, matIDR, matID24, '-dir', 1, 2, 3) #Joint
    op.element('elasticBeamColumn', 66, 68, 69 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('forceBeamColumn', 67, 69, 70, geotraf1, intTag11, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 68, 70, 71 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('zeroLength', 69, 71, 72, '-mat', matIDR, matIDR, matID22, '-dir', 1, 2, 3) #Joint
    op.element('zeroLength', 70, 72, 73, '-mat', matIDR, matIDR, matID22, '-dir', 1, 2, 3) #Joint
    op.element('elasticBeamColumn', 71, 73, 74 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('forceBeamColumn', 72, 74, 75, geotraf1, intTag12, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 73, 75, 76 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('zeroLength', 74, 76, 77, '-mat', matIDR, matIDR, matID20, '-dir', 1, 2, 3) #Joint
    op.element('zeroLength', 75, 77, 78, '-mat', matIDR, matIDR, matID20, '-dir', 1, 2, 3) #Joint
    op.element('elasticBeamColumn', 76, 78, 79 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('forceBeamColumn', 77, 79, 80, geotraf1, intTag13, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 78, 80, 81 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('zeroLength', 79, 81, 82, '-mat', matIDR, matIDR, matID18, '-dir', 1, 2, 3) #Joint
    op.element('zeroLength', 80, 82, 83, '-mat', matIDR, matIDR, matID18, '-dir', 1, 2, 3) #Joint
    op.element('elasticBeamColumn', 81, 83, 84 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('forceBeamColumn', 82, 84, 85, geotraf1, intTag14, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 83, 85, 86 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('zeroLength', 84, 86, 87, '-mat', matIDR, matIDR, matID16, '-dir', 1, 2, 3) #Joint


    op.element('forceBeamColumn', 85, 88, 89, geotraf1, intTag9, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 86, 89, 90 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('zeroLength', 87, 90, 91, '-mat', matIDR, matIDR, matID26, '-dir', 1, 2, 3) #Joint
    op.element('zeroLength', 88, 91, 92, '-mat', matIDR, matIDR, matID26, '-dir', 1, 2, 3) #Joint
    op.element('elasticBeamColumn', 89, 92, 93 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('forceBeamColumn', 90, 93, 94, geotraf1, intTag10, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 91, 94, 95 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('zeroLength', 92, 95, 96, '-mat', matIDR, matIDR, matID24, '-dir', 1, 2, 3) #Joint
    op.element('zeroLength', 93, 96, 97, '-mat', matIDR, matIDR, matID24, '-dir', 1, 2, 3) #Joint
    op.element('elasticBeamColumn', 94, 97, 98 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('forceBeamColumn', 95, 98, 99, geotraf1, intTag11, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 96, 99, 100 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('zeroLength', 97, 100, 101, '-mat', matIDR, matIDR, matID22, '-dir', 1, 2, 3) #Joint
    op.element('zeroLength', 98, 101, 102, '-mat', matIDR, matIDR, matID22, '-dir', 1, 2, 3) #Joint
    op.element('elasticBeamColumn', 99, 102, 103 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('forceBeamColumn', 100, 103, 104, geotraf1, intTag12, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 101, 104, 105 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('zeroLength', 102, 105, 106, '-mat', matIDR, matIDR, matID20, '-dir', 1, 2, 3) #Joint
    op.element('zeroLength', 103, 106, 107, '-mat', matIDR, matIDR, matID20, '-dir', 1, 2, 3) #Joint
    op.element('elasticBeamColumn', 104, 107, 108 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('forceBeamColumn', 105, 108, 109, geotraf1, intTag13, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 106, 109, 110 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('zeroLength', 107, 110, 111, '-mat', matIDR, matIDR, matID18, '-dir', 1, 2, 3) #Joint
    op.element('zeroLength', 108, 111, 112, '-mat', matIDR, matIDR, matID18, '-dir', 1, 2, 3) #Joint
    op.element('elasticBeamColumn', 109, 112, 113 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('forceBeamColumn', 110, 113, 114, geotraf1, intTag14, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 111, 114, 115 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('zeroLength', 112, 115, 116, '-mat', matIDR, matIDR, matID16, '-dir', 1, 2, 3) #Joint


    op.element('forceBeamColumn', 113, 117, 118, geotraf1, intTag3, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 114, 118, 119 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('zeroLength', 115, 119, 120, '-mat', matIDR, matIDR, matID25, '-dir', 1, 2, 3) #Joint
    op.element('zeroLength', 116, 120, 121, '-mat', matIDR, matIDR, matID25, '-dir', 1, 2, 3) #Joint
    op.element('elasticBeamColumn', 117, 121, 122 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('forceBeamColumn', 118, 122, 123, geotraf1, intTag4, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 119, 123, 124 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('zeroLength', 120, 124, 125, '-mat', matIDR, matIDR, matID23, '-dir', 1, 2, 3) #Joint
    op.element('zeroLength', 121, 125, 126, '-mat', matIDR, matIDR, matID23, '-dir', 1, 2, 3) #Joint
    op.element('elasticBeamColumn', 122, 126, 127 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('forceBeamColumn', 123, 127, 128, geotraf1, intTag5, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 124, 128, 129 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('zeroLength', 125, 129, 130, '-mat', matIDR, matIDR, matID21, '-dir', 1, 2, 3) #Joint
    op.element('zeroLength', 126, 130, 131, '-mat', matIDR, matIDR, matID21, '-dir', 1, 2, 3) #Joint
    op.element('elasticBeamColumn', 127, 131, 132 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('forceBeamColumn', 128, 132, 133, geotraf1, intTag6, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 129, 133, 134 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('zeroLength', 130, 134, 135, '-mat', matIDR, matIDR, matID19, '-dir', 1, 2, 3) #Joint
    op.element('zeroLength', 131, 135, 136, '-mat', matIDR, matIDR, matID19, '-dir', 1, 2, 3) #Joint
    op.element('elasticBeamColumn', 132, 136, 137 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('forceBeamColumn', 133, 137, 138, geotraf1, intTag7, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 134, 138, 139 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('zeroLength', 135, 139, 140, '-mat', matIDR, matIDR, matID17, '-dir', 1, 2, 3) #Joint
    op.element('zeroLength', 136, 140, 141, '-mat', matIDR, matIDR, matID17, '-dir', 1, 2, 3) #Joint
    op.element('elasticBeamColumn', 137, 141, 142 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('forceBeamColumn', 138, 142, 143, geotraf1, intTag8, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 139, 143, 144 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('zeroLength', 140, 144, 145, '-mat', matIDR, matIDR, matID15, '-dir', 1, 2, 3) #Joint


    #Beams
    #1st story

    op.element('elasticBeamColumn', 141, 4, 146 , Ar, 25000000.0, Ir, geotraf1)
    op.element('forceBeamColumn', 142, 146, 147, geotraf1, intTag1, '-iter', 1000, 1e-12) #Beam
    op.element('elasticBeamColumn', 143, 147, 33 , Ar, 25000000.0, Ir, geotraf1)
    op.element('elasticBeamColumn', 144, 33, 148 , Ar, 25000000.0, Ir, geotraf1)
    op.element('forceBeamColumn', 145, 148, 149, geotraf1, intTag1, '-iter', 1000, 1e-12) #Beam
    op.element('elasticBeamColumn', 146, 149, 62 , Ar, 25000000.0, Ir, geotraf1)
    op.element('elasticBeamColumn', 147, 62, 150 , Ar, 25000000.0, Ir, geotraf1)
    op.element('forceBeamColumn', 148, 150, 151, geotraf1, intTag1, '-iter', 1000, 1e-12) #Beam
    op.element('elasticBeamColumn', 149, 151, 91 , Ar, 25000000.0, Ir, geotraf1)
    op.element('elasticBeamColumn', 150, 91, 152 , Ar, 25000000.0, Ir, geotraf1)
    op.element('forceBeamColumn', 151, 152, 153, geotraf1, intTag1, '-iter', 1000, 1e-12) #Beam
    op.element('elasticBeamColumn', 152, 153, 120 , Ar, 25000000.0, Ir, geotraf1)


    #2nd story

    op.element('elasticBeamColumn', 153, 9, 154 , Ar, 25000000.0, Ir, geotraf1)
    op.element('forceBeamColumn', 154, 154, 155, geotraf1, intTag1, '-iter', 1000, 1e-12) #Beam
    op.element('elasticBeamColumn', 155, 155, 38 , Ar, 25000000.0, Ir, geotraf1)
    op.element('elasticBeamColumn', 156, 38, 156 , Ar, 25000000.0, Ir, geotraf1)
    op.element('forceBeamColumn', 157, 156, 157, geotraf1, intTag1, '-iter', 1000, 1e-12) #Beam
    op.element('elasticBeamColumn', 158, 157, 67 , Ar, 25000000.0, Ir, geotraf1)
    op.element('elasticBeamColumn', 159, 67, 158 , Ar, 25000000.0, Ir, geotraf1)
    op.element('forceBeamColumn', 160, 158, 159, geotraf1, intTag1, '-iter', 1000, 1e-12) #Beam
    op.element('elasticBeamColumn', 161, 159, 96 , Ar, 25000000.0, Ir, geotraf1)
    op.element('elasticBeamColumn', 162, 96, 160 , Ar, 25000000.0, Ir, geotraf1)
    op.element('forceBeamColumn', 163, 160, 161, geotraf1, intTag1, '-iter', 1000, 1e-12) #Beam
    op.element('elasticBeamColumn', 164, 161, 125 , Ar, 25000000.0, Ir, geotraf1)


    #3rd story

    op.element('elasticBeamColumn', 165, 14, 162 , Ar, 25000000.0, Ir, geotraf1)
    op.element('forceBeamColumn', 166, 162, 163, geotraf1, intTag1, '-iter', 1000, 1e-12) #Beam
    op.element('elasticBeamColumn', 167, 163, 43 , Ar, 25000000.0, Ir, geotraf1)
    op.element('elasticBeamColumn', 168, 43, 164 , Ar, 25000000.0, Ir, geotraf1)
    op.element('forceBeamColumn', 169, 164, 165, geotraf1, intTag1, '-iter', 1000, 1e-12) #Beam
    op.element('elasticBeamColumn', 170, 165, 72 , Ar, 25000000.0, Ir, geotraf1)
    op.element('elasticBeamColumn', 171, 72, 166 , Ar, 25000000.0, Ir, geotraf1)
    op.element('forceBeamColumn', 172, 166, 167, geotraf1, intTag1, '-iter', 1000, 1e-12) #Beam
    op.element('elasticBeamColumn', 173, 167, 101 , Ar, 25000000.0, Ir, geotraf1)
    op.element('elasticBeamColumn', 174, 101, 168 , Ar, 25000000.0, Ir, geotraf1)
    op.element('forceBeamColumn', 175, 168, 169, geotraf1, intTag1, '-iter', 1000, 1e-12) #Beam
    op.element('elasticBeamColumn', 176, 169, 130 , Ar, 25000000.0, Ir, geotraf1)


    #4th story

    op.element('elasticBeamColumn', 177, 19, 170 , Ar, 25000000.0, Ir, geotraf1)
    op.element('forceBeamColumn', 178, 170, 171, geotraf1, intTag2, '-iter', 1000, 1e-12) #Beam
    op.element('elasticBeamColumn', 179, 171, 48 , Ar, 25000000.0, Ir, geotraf1)
    op.element('elasticBeamColumn', 180, 48, 172 , Ar, 25000000.0, Ir, geotraf1)
    op.element('forceBeamColumn', 181, 172, 173, geotraf1, intTag2, '-iter', 1000, 1e-12) #Beam
    op.element('elasticBeamColumn', 182, 173, 77 , Ar, 25000000.0, Ir, geotraf1)
    op.element('elasticBeamColumn', 183, 77, 174 , Ar, 25000000.0, Ir, geotraf1)
    op.element('forceBeamColumn', 184, 174, 175, geotraf1, intTag2, '-iter', 1000, 1e-12) #Beam
    op.element('elasticBeamColumn', 185, 175, 106 , Ar, 25000000.0, Ir, geotraf1)
    op.element('elasticBeamColumn', 186, 106, 176 , Ar, 25000000.0, Ir, geotraf1)
    op.element('forceBeamColumn', 187, 176, 177, geotraf1, intTag2, '-iter', 1000, 1e-12) #Beam
    op.element('elasticBeamColumn', 188, 177, 135 , Ar, 25000000.0, Ir, geotraf1)


    #5th story

    op.element('elasticBeamColumn', 189, 24, 178 , Ar, 25000000.0, Ir, geotraf1)
    op.element('forceBeamColumn', 190, 178, 179, geotraf1, intTag2, '-iter', 1000, 1e-12) #Beam
    op.element('elasticBeamColumn', 191, 179, 53 , Ar, 25000000.0, Ir, geotraf1)
    op.element('elasticBeamColumn', 192, 53, 180 , Ar, 25000000.0, Ir, geotraf1)
    op.element('forceBeamColumn', 193, 180, 181, geotraf1, intTag2, '-iter', 1000, 1e-12) #Beam
    op.element('elasticBeamColumn', 194, 181, 82 , Ar, 25000000.0, Ir, geotraf1)
    op.element('elasticBeamColumn', 195, 82, 182 , Ar, 25000000.0, Ir, geotraf1)
    op.element('forceBeamColumn', 196, 182, 183, geotraf1, intTag2, '-iter', 1000, 1e-12) #Beam
    op.element('elasticBeamColumn', 197, 183, 111 , Ar, 25000000.0, Ir, geotraf1)
    op.element('elasticBeamColumn', 198, 111, 184 , Ar, 25000000.0, Ir, geotraf1)
    op.element('forceBeamColumn', 199, 184, 185, geotraf1, intTag2, '-iter', 1000, 1e-12) #Beam
    op.element('elasticBeamColumn', 200, 185, 140 , Ar, 25000000.0, Ir, geotraf1)


    #6th story

    op.element('elasticBeamColumn', 201, 29, 186 , Ar, 25000000.0, Ir, geotraf1)
    op.element('forceBeamColumn', 202, 186, 187, geotraf1, intTag2, '-iter', 1000, 1e-12) #Beam
    op.element('elasticBeamColumn', 203, 187, 58 , Ar, 25000000.0, Ir, geotraf1)
    op.element('elasticBeamColumn', 204, 58, 188 , Ar, 25000000.0, Ir, geotraf1)
    op.element('forceBeamColumn', 205, 188, 189, geotraf1, intTag2, '-iter', 1000, 1e-12) #Beam
    op.element('elasticBeamColumn', 206, 189, 87 , Ar, 25000000.0, Ir, geotraf1)
    op.element('elasticBeamColumn', 207, 87, 190 , Ar, 25000000.0, Ir, geotraf1)
    op.element('forceBeamColumn', 208, 190, 191, geotraf1, intTag2, '-iter', 1000, 1e-12) #Beam
    op.element('elasticBeamColumn', 209, 191, 116 , Ar, 25000000.0, Ir, geotraf1)
    op.element('elasticBeamColumn', 210, 116, 192 , Ar, 25000000.0, Ir, geotraf1)
    op.element('forceBeamColumn', 211, 192, 193, geotraf1, intTag2, '-iter', 1000, 1e-12) #Beam
    op.element('elasticBeamColumn', 212, 193, 145 , Ar, 25000000.0, Ir, geotraf1)


    op.element('zeroLength', 213, 3, 5,   '-mat', matIDR, matIDR, '-dir', 2, 3)
    op.element('zeroLength', 214, 8, 10, '-mat', matIDR, matIDR, '-dir', 2, 3)
    op.element('zeroLength', 215, 13, 15, '-mat', matIDR, matIDR, '-dir', 2, 3)
    op.element('zeroLength', 216, 18, 20, '-mat', matIDR, matIDR, '-dir', 2, 3)
    op.element('zeroLength', 217, 23, 25, '-mat', matIDR, matIDR, '-dir', 2, 3)

    op.element('zeroLength', 218, 32, 34, '-mat', matIDR, matIDR, '-dir', 2, 3)
    op.element('zeroLength', 219, 37, 39, '-mat', matIDR, matIDR, '-dir', 2, 3)
    op.element('zeroLength', 220, 42, 44, '-mat', matIDR, matIDR, '-dir', 2, 3)
    op.element('zeroLength', 221, 47, 49, '-mat', matIDR, matIDR, '-dir', 2, 3)
    op.element('zeroLength', 222, 52, 54, '-mat', matIDR, matIDR, '-dir', 2, 3)

    op.element('zeroLength', 223, 61, 63, '-mat', matIDR, matIDR, '-dir', 2, 3)
    op.element('zeroLength', 224, 66, 68, '-mat', matIDR, matIDR, '-dir', 2, 3)
    op.element('zeroLength', 225, 71, 73, '-mat', matIDR, matIDR, '-dir', 2, 3)
    op.element('zeroLength', 226, 76, 78, '-mat', matIDR, matIDR, '-dir', 2, 3)
    op.element('zeroLength', 227, 81, 83, '-mat', matIDR, matIDR, '-dir', 2, 3)

    op.element('zeroLength', 228, 90, 92, '-mat', matIDR, matIDR, '-dir', 2, 3)
    op.element('zeroLength', 229, 95, 97, '-mat', matIDR, matIDR, '-dir', 2, 3)
    op.element('zeroLength', 230, 100, 102, '-mat', matIDR, matIDR, '-dir', 2, 3)
    op.element('zeroLength', 231, 105, 107, '-mat', matIDR, matIDR, '-dir', 2, 3)
    op.element('zeroLength', 232, 110, 112, '-mat', matIDR, matIDR, '-dir', 2, 3)

    op.element('zeroLength', 233, 119, 121, '-mat', matIDR, matIDR, '-dir', 2, 3)
    op.element('zeroLength', 234, 124, 126, '-mat', matIDR, matIDR, '-dir', 2, 3)
    op.element('zeroLength', 235, 129, 131, '-mat', matIDR, matIDR, '-dir', 2, 3)
    op.element('zeroLength', 236, 134, 136, '-mat', matIDR, matIDR, '-dir', 2, 3)
    op.element('zeroLength', 237, 139, 141, '-mat', matIDR, matIDR, '-dir', 2, 3)


    # 8th step: Apply of load and gravity with static analysis

    # Concentrated weight on nodes
    Wint = -252
    Wext = -126

    op.timeSeries('Constant', 1)
    op.pattern('Plain', 1, 1)

    op.load(4, 0, Wext, 0)
    op.load(9, 0, Wext, 0)
    op.load(14, 0, Wext, 0)
    op.load(19, 0, Wext, 0)
    op.load(24, 0, Wext, 0)
    op.load(29, 0, Wext, 0)

    op.load(33, 0,  Wint, 0)
    op.load(38, 0, Wint, 0)
    op.load(43, 0,  Wint, 0)
    op.load(48, 0, Wint, 0)
    op.load(53, 0,  Wint, 0)
    op.load(58, 0, Wint, 0)

    op.load(62, 0,  Wint, 0)
    op.load(67, 0, Wint, 0)
    op.load(72, 0,  Wint, 0)
    op.load(77, 0, Wint, 0)
    op.load(82, 0,  Wint, 0)
    op.load(87, 0, Wint, 0)

    op.load(91, 0,  Wint, 0)
    op.load(96, 0, Wint, 0)
    op.load(101, 0,  Wint, 0)
    op.load(106, 0, Wint, 0)
    op.load(111, 0,  Wint, 0)
    op.load(116, 0, Wint, 0)

    op.load(120, 0,  Wext, 0)
    op.load(125, 0,  Wext, 0)
    op.load(130, 0,  Wext, 0)
    op.load(135, 0,  Wext, 0)
    op.load(140, 0,  Wext, 0)
    op.load(145, 0,  Wext, 0)


    #Analysis command for static analysis

    op.constraints('Transformation')			
    op.numberer('RCM')				
    op.system('BandGeneral')			
    op.test('NormDispIncr', 1.0e-8, 200)
    op.algorithm('Newton')				
    NstepGravity = 10 # number of steps
    DGravity =  1.0/NstepGravity # load increment
    op.integrator('LoadControl', DGravity)		
    op.analysis('Static')					
    ok = op.analyze(NstepGravity)

    op.loadConst('-time', 0.0) # maintain constant gravity loads and reset time to zero

    if(ok == 0):
        print("Gravity Loads were successfully applied to the Model!")
    else:
        print("Gravity Loads could not be applied to the Model!")
        


    # 9th Step: Eigenvalue Analysis

    omega = []
    freq =  []
    T = []

    lamb = op.eigen(4)


    for lam in lamb:
        omega.append((lam)**0.5)
        freq.append((lam)**0.5/(2*np.pi))
        T.append((2*np.pi)/(lam)**0.5)

    for t in range(len(T)):
        print('T'+str(t+1)+' = '+str(T[t])+' s')

                        


    xDamp = 0.05					# damping ratio
    MpropSwitch = 1.0
    KcurrSwitch = 0.0
    KcommSwitch = 1.0
    KinitSwitch = 0.0
    nEigenI = 1		# mode 1
    nEigenJ = 3		# mode 2
    lambdaN = op.eigen(nEigenJ)			# eigenvalue analysis for nEigenJ modes
    lambdaI = lambdaN[nEigenI-1] 		# eigenvalue mode i
    lambdaJ = lambdaN[nEigenJ-1] 	# eigenvalue mode j
    omegaI = lambdaI**0.5
    omegaJ = lambdaJ**0.5
    alphaM = MpropSwitch*xDamp*(2*omegaI*omegaJ)/(omegaI+omegaJ) # M-prop. damping; D = alphaM*M
    betaKcurr = KcurrSwitch*2*xDamp/(omegaI+omegaJ)        	# current-K;      +beatKcurr*KCurrent
    betaKcomm = KcommSwitch*2*xDamp/(omegaI+omegaJ)   		# last-committed K;   +betaKcomm*KlastCommitt
    betaKinit = KinitSwitch*2*xDamp/(omegaI+omegaJ)         # initial-K;     +beatKinit*Kini

    op.rayleigh(alphaM, betaKcurr, betaKinit, betaKcomm)   


    #Run Dynamic Nonlinear time history analysis 
    print('Running NLTH Analysis, GM '+str(gm+1)+'...')


    facc = np.loadtxt('C:/Users/rmeri/Documents/UCL/Surrogate_Modelling/Ground Motions/Records/GM'+str(gm+1)+'.txt')
    acc = facc[:,1]
    dts = facc[1,0]

    Npts = len(acc)

    g = 9.805

    dta = dts/10
    TmaxAnalysis = dts*Npts
    GMfatt =  g

    IDLoadTag = 100
    IDTimeSeries = 1000


    #Define time series
    op.timeSeries('Path',IDTimeSeries,'-dt',dts,'-values',*acc,'-factor',GMfatt)


    op.recorder('Node', '-file', direc+'/FloorAcc_'+str(gm+1)+'.txt', '-timeSeries', IDTimeSeries, '-time', '-node', 4, 9, 14, 19, 24, 29, '-dof', 1, 'accel')

    #Define load pattern
    op.pattern('UniformExcitation',IDLoadTag,1,'-accel',IDTimeSeries)



    Tol = 1e-8                          # convergence tolerance for test
    op.wipeAnalysis()
    op.integrator('Newmark', 0.5, 0.25) # determine the next time step for an analysis
    op.numberer('RCM')                  # renumber dof's to minimize band-width (optimization), if you want to
    op.system('BandGeneral')            # how to store and solve the system of equations in the analysis
    op.constraints('Plain')             # how it handles boundary conditions
    op.test('EnergyIncr', Tol, 50)      # determine if convergence has been achieved at the end of an iteration step
    op.algorithm('Newton')              # use Newton
    op.analysis('Transient') # define type of analysis static or transient

    ok =  op.analyze(10*Npts, dta)         # actually perform analysis; returns ok=0 if analysis was successful

    if(ok != 0):                    # analysis was not successful.
        # --------------------------------------------------------------------------------------------------
        # change some analysis parameters to achieve convergence
        # performance is slower inside this loop
        #    Time-controlled analysis
        ok = 0
        controlTime = op.getTime()
        while(controlTime < TmaxAnalysis and ok == 0):
            controlTime = op.getTime()
            ok = op.analyze(1, dta)
            if(ok != 0):
                print("Trying Newton with Initial Tangent ..")
                op.test('NormDispIncr', 1.0e-6, 100000, 0)
                op.algorithm('Newton', '-initial')
                ok = op.analyze(1, dta)
                op.test('EnergyIncr', Tol, 50)
                op.algorithm('Newton')
            if(ok != 0):
                print("Trying Broyden ..")
                op.test('NormDispIncr', 1.0e-6, 100000,  0)
                op.algorithm('Broyden', 8)
                ok = op.analyze(1, dta)
                op.algorithm('Newton')
            if(ok != 0):
                print("Trying NewtonWithLineSearch ..")
                op.algorithm('NewtonLineSearch', 0.8)
                ok = op.analyze(1, dta)
                op.algorithm('Newton')
            if(ok != 0):
                print("Trying KrylovNewton ..")
                op.algorithm(KrylovNewton) 
                ok = op.analyze(1, dta)
                op.algorithm('Newton')      

    print("Ground Motion Done. End Time:"+str(op.getTime()))
    op.wipe()
