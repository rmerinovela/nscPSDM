#8-storey RC Frame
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

direc = './ResultsS8'

if(os.path.exists(direc)==False):
    os.mkdir(direc)

for gm in range(125,150):   

 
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
    op.node(29, 0.0,  19.8, '-mass', nmassE, nmassE, 0)    # mass 
    op.node(30, 0.0,  19.8)    # spring
    op.node(31, 0.0,  20.1)    # rigid
    op.node(32, 0.0,  22.8)    # rigid
    op.node(33, 0.0,  23.1)    # spring
    op.node(34, 0.0,  23.1, '-mass', nmassE, nmassE, 0)    # mass 
    op.node(35, 0.0,  23.1)    # spring
    op.node(36, 0.0,  23.4)    # rigid
    op.node(37, 0.0,  26.1)    # rigid
    op.node(38, 0.0,  26.4)    # spring
    op.node(39, 0.0,  26.4, '-mass', nmassE, nmassE, 0)    # mass - end of nodes column x = 0.0 


    op.node(40,  5.5,  0.0)    #constraint
    op.node(41,  5.5,  3.0)    #rigid
    op.node(42,  5.5,  3.3)    # spring
    op.node(43,  5.5,  3.3, '-mass', nmassI, nmassI, 0)    # mass
    op.node(44,  5.5,  3.3)    # spring
    op.node(45,  5.5,  3.6)    #rigid
    op.node(46,  5.5,  6.3)    #rigid
    op.node(47,  5.5,  6.6)    # spring
    op.node(48,  5.5,  6.6, '-mass', nmassI, nmassI, 0)    # mass
    op.node(49, 5.5,  6.6)    # spring
    op.node(50, 5.5,  6.9)    # rigid
    op.node(51, 5.5,  9.6)    # rigid
    op.node(52, 5.5,  9.9)    # spring
    op.node(53, 5.5,  9.9, '-mass', nmassI, nmassI, 0)    # mass
    op.node(54, 5.5,  9.9)    # spring
    op.node(55, 5.5,  10.2)    # rigid
    op.node(56, 5.5,  12.9)    # rigid
    op.node(57, 5.5,  13.2)    # spring
    op.node(58, 5.5,  13.2, '-mass', nmassI, nmassI, 0)    # mass 
    op.node(59, 5.5,  13.2)    # spring
    op.node(60, 5.5,  13.5)    # rigid
    op.node(61, 5.5,  16.2)    # rigid
    op.node(62, 5.5,  16.5)    # spring
    op.node(63, 5.5,  16.5, '-mass', nmassI, nmassI, 0)    # mass
    op.node(64, 5.5,  16.5)    # spring
    op.node(65, 5.5,  16.8)    # rigid
    op.node(66, 5.5,  19.5)    # rigid
    op.node(67, 5.5,  19.8)    # spring
    op.node(68, 5.5,  19.8, '-mass', nmassI, nmassI, 0)    # mass 
    op.node(69, 5.5,  19.8)    # spring
    op.node(70, 5.5,  20.1)    # rigid
    op.node(71, 5.5,  22.8)    # rigid
    op.node(72, 5.5,  23.1)    # spring
    op.node(73, 5.5,  23.1, '-mass', nmassI, nmassI, 0)    # mass 
    op.node(74, 5.5,  23.1)    # spring
    op.node(75, 5.5,  23.4)    # rigid
    op.node(76, 5.5,  26.1)    # rigid
    op.node(77, 5.5,  26.4)    # spring
    op.node(78, 5.5,  26.4, '-mass', nmassI, nmassI, 0)    # mass - end of nodes column x = 5.5 


    op.node(79,  11.0,  0.0)    #constraint
    op.node(80,  11.0,  3.0)    #rigid
    op.node(81,  11.0,  3.3)    # spring
    op.node(82,  11.0,  3.3, '-mass', nmassI, nmassI, 0)    # mass
    op.node(83,  11.0,  3.3)    # spring
    op.node(84,  11.0,  3.6)    #rigid
    op.node(85,  11.0,  6.3)    #rigid
    op.node(86,  11.0,  6.6)    # spring
    op.node(87,  11.0,  6.6, '-mass', nmassI, nmassI, 0)    # mass
    op.node(88, 11.0,  6.6)    # spring
    op.node(89, 11.0,  6.9)    # rigid
    op.node(90, 11.0,  9.6)    # rigid
    op.node(91, 11.0,  9.9)    # spring
    op.node(92, 11.0,  9.9, '-mass', nmassI, nmassI, 0)    # mass
    op.node(93, 11.0,  9.9)    # spring
    op.node(94, 11.0,  10.2)    # rigid
    op.node(95, 11.0,  12.9)    # rigid
    op.node(96, 11.0,  13.2)    # spring
    op.node(97, 11.0,  13.2, '-mass', nmassI, nmassI, 0)    # mass 
    op.node(98, 11.0,  13.2)    # spring
    op.node(99, 11.0,  13.5)    # rigid
    op.node(100, 11.0,  16.2)    # rigid
    op.node(101, 11.0,  16.5)    # spring
    op.node(102, 11.0,  16.5, '-mass', nmassI, nmassI, 0)    # mass
    op.node(103, 11.0,  16.5)    # spring
    op.node(104, 11.0,  16.8)    # rigid
    op.node(105, 11.0,  19.5)    # rigid
    op.node(106, 11.0,  19.8)    # spring
    op.node(107, 11.0,  19.8, '-mass', nmassI, nmassI, 0)    # mass 
    op.node(108, 11.0,  19.8)    # spring
    op.node(109, 11.0,  20.1)    # rigid
    op.node(110, 11.0,  22.8)    # rigid
    op.node(111, 11.0,  23.1)    # spring
    op.node(112, 11.0,  23.1, '-mass', nmassI, nmassI, 0)    # mass 
    op.node(113, 11.0,  23.1)    # spring
    op.node(114, 11.0,  23.4)    # rigid
    op.node(115, 11.0,  26.1)    # rigid
    op.node(116, 11.0,  26.4)    # spring
    op.node(117, 11.0,  26.4, '-mass', nmassI, nmassI, 0)    # mass - end of nodes column x = 11.0


    op.node(118,  16.5,  0.0)    #constraint
    op.node(119,  16.5,  3.0)    #rigid
    op.node(120,  16.5,  3.3)    # spring
    op.node(121,  16.5,  3.3, '-mass', nmassI, nmassI, 0)    # mass
    op.node(122,  16.5,  3.3)    # spring
    op.node(123,  16.5,  3.6)    #rigid
    op.node(124,  16.5,  6.3)    #rigid
    op.node(125,  16.5,  6.6)    # spring
    op.node(126,  16.5,  6.6, '-mass', nmassI, nmassI, 0)    # mass
    op.node(127, 16.5,  6.6)    # spring
    op.node(128, 16.5,  6.9)    # rigid
    op.node(129, 16.5,  9.6)    # rigid
    op.node(130, 16.5,  9.9)    # spring
    op.node(131, 16.5,  9.9, '-mass', nmassI, nmassI, 0)    # mass
    op.node(132, 16.5,  9.9)    # spring
    op.node(133, 16.5,  10.2)    # rigid
    op.node(134, 16.5,  12.9)    # rigid
    op.node(135, 16.5,  13.2)    # spring
    op.node(136, 16.5,  13.2, '-mass', nmassI, nmassI, 0)    # mass 
    op.node(137, 16.5,  13.2)    # spring
    op.node(138, 16.5,  13.5)    # rigid
    op.node(139, 16.5,  16.2)    # rigid
    op.node(140, 16.5,  16.5)    # spring
    op.node(141, 16.5,  16.5, '-mass', nmassI, nmassI, 0)    # mass
    op.node(142, 16.5,  16.5)    # spring
    op.node(143, 16.5,  16.8)    # rigid
    op.node(144, 16.5,  19.5)    # rigid
    op.node(145, 16.5,  19.8)    # spring
    op.node(146, 16.5,  19.8, '-mass', nmassI, nmassI, 0)    # mass 
    op.node(147, 16.5,  19.8)    # spring
    op.node(148, 16.5,  20.1)    # rigid
    op.node(149, 16.5,  22.8)    # rigid
    op.node(150, 16.5,  23.1)    # spring
    op.node(151, 16.5,  23.1, '-mass', nmassI, nmassI, 0)    # mass 
    op.node(152, 16.5,  23.1)    # spring
    op.node(153, 16.5,  23.4)    # rigid
    op.node(154, 16.5,  26.1)    # rigid
    op.node(155, 16.5,  26.4)    # spring
    op.node(156, 16.5,  26.4, '-mass', nmassI, nmassI, 0)    # mass - end of nodes column x = 16.5 


    op.node(157,  22.0,  0.0)    #constraint
    op.node(158,  22.0,  3.0)    #rigid
    op.node(159,  22.0,  3.3)    # spring
    op.node(160,  22.0,  3.3, '-mass', nmassE, nmassE, 0)    # mass
    op.node(161,  22.0,  3.3)    # spring
    op.node(162,  22.0,  3.6)    #rigid
    op.node(163,  22.0,  6.3)    #rigid
    op.node(164,  22.0,  6.6)    # spring
    op.node(165,  22.0,  6.6, '-mass', nmassE, nmassE, 0)    # mass
    op.node(166, 22.0,  6.6)    # spring
    op.node(167, 22.0,  6.9)    # rigid
    op.node(168, 22.0,  9.6)    # rigid
    op.node(169, 22.0,  9.9)    # spring
    op.node(170, 22.0,  9.9, '-mass', nmassE, nmassE, 0)    # mass
    op.node(171, 22.0,  9.9)    # spring
    op.node(172, 22.0,  10.2)    # rigid
    op.node(173, 22.0,  12.9)    # rigid
    op.node(174, 22.0,  13.2)    # spring
    op.node(175, 22.0,  13.2, '-mass', nmassE, nmassE, 0)    # mass 
    op.node(176, 22.0,  13.2)    # spring
    op.node(177, 22.0,  13.5)    # rigid
    op.node(178, 22.0,  16.2)    # rigid
    op.node(179, 22.0,  16.5)    # spring
    op.node(180, 22.0,  16.5, '-mass', nmassE, nmassE, 0)    # mass
    op.node(181, 22.0,  16.5)    # spring
    op.node(182, 22.0,  16.8)    # rigid
    op.node(183, 22.0,  19.5)    # rigid
    op.node(184, 22.0,  19.8)    # spring
    op.node(185, 22.0,  19.8, '-mass', nmassE, nmassE, 0)    # mass 
    op.node(186, 22.0,  19.8)    # spring
    op.node(187, 22.0,  20.1)    # rigid
    op.node(188, 22.0,  22.8)    # rigid
    op.node(189, 22.0,  23.1)    # spring
    op.node(190, 22.0,  23.1, '-mass', nmassE, nmassE, 0)    # mass 
    op.node(191, 22.0,  23.1)    # spring
    op.node(192, 22.0,  23.4)    # rigid
    op.node(193, 22.0,  26.1)    # rigid
    op.node(194, 22.0,  26.4)    # spring
    op.node(195, 22.0,  26.4, '-mass', nmassE, nmassE, 0)    # mass - end of nodes column x = 22.0 


    # Beams 1st floor
    op.node(196,  0.3,  3.3)  
    op.node(197,  5.2,  3.3)
    op.node(198,  5.8,  3.3)
    op.node(199,  10.7, 3.3)
    op.node(200, 11.3, 3.3)
    op.node(201, 16.2, 3.3)
    op.node(202, 16.8, 3.3)
    op.node(203, 21.7, 3.3)

    #Beams 2nd floor
    op.node(204, 0.3,  6.6)
    op.node(205, 5.2,  6.6)
    op.node(206, 5.8,  6.6)
    op.node(207, 10.7, 6.6)
    op.node(208, 11.3, 6.6)
    op.node(209, 16.2, 6.6)
    op.node(210, 16.8, 6.6)
    op.node(211, 21.7, 6.6)

    #Beams 3rd floor
    op.node(212, 0.3,  9.9)
    op.node(213, 5.2,  9.9)
    op.node(214, 5.8,  9.9)
    op.node(215, 10.7, 9.9)
    op.node(216, 11.3, 9.9)
    op.node(217, 16.2, 9.9)
    op.node(218, 16.8, 9.9)
    op.node(219, 21.7, 9.9)

    #Beams 4th floor
    op.node(220, 0.3,  13.2)
    op.node(221, 5.2,  13.2)
    op.node(222, 5.8,  13.2)
    op.node(223, 10.7, 13.2)
    op.node(224, 11.3, 13.2)
    op.node(225, 16.2, 13.2)
    op.node(226, 16.8, 13.2)
    op.node(227, 21.7, 13.2)

    #Beams 5th floor
    op.node(228, 0.3,  16.5)
    op.node(229, 5.2,  16.5)
    op.node(230, 5.8,  16.5)
    op.node(231, 10.7, 16.5)
    op.node(232, 11.3, 16.5)
    op.node(233, 16.2, 16.5)
    op.node(234, 16.8, 16.5)
    op.node(235, 21.7, 16.5)

    #Beams 6th floor
    op.node(236, 0.3,  19.8)
    op.node(237, 5.2,  19.8)
    op.node(238, 5.8,  19.8)
    op.node(239, 10.7, 19.8)
    op.node(240, 11.3, 19.8)
    op.node(241, 16.2, 19.8)
    op.node(242, 16.8, 19.8)
    op.node(243, 21.7, 19.8)

    #Beams 7th floor
    op.node(244, 0.3,  23.1)
    op.node(245, 5.2,  23.1)
    op.node(246, 5.8,  23.1)
    op.node(247, 10.7, 23.1)
    op.node(248, 11.3, 23.1)
    op.node(249, 16.2, 23.1)
    op.node(250, 16.8, 23.1)
    op.node(251, 21.7, 23.1)

    #Beams 8th floor
    op.node(252, 0.3,  26.4)
    op.node(253, 5.2,  26.4)
    op.node(254, 5.8,  26.4)
    op.node(255, 10.7, 26.4)
    op.node(256, 11.3, 26.4)
    op.node(257, 16.2, 26.4)
    op.node(258, 16.8, 26.4)
    op.node(259, 21.7, 26.4)


    # 2nd step: Boundary Conditions

    op.fix(1,    1,	1,	1) 
    op.fix(40,   1,	1,	1) 
    op.fix(79,   1,	1,	1) 
    op.fix(118,  1,	1,	1) 
    op.fix(157,  1,	1,	1) 

    # 3rd step: Constraints
    #Rigid Diaphragm


    op.equalDOF(4, 43,	1)
    op.equalDOF(4, 82,	1)
    op.equalDOF(4, 121,	1)
    op.equalDOF(4, 160,	1)

    op.equalDOF(9, 48,	1)
    op.equalDOF(9, 87,	1)
    op.equalDOF(9, 126,	1)
    op.equalDOF(9, 165,	1)

    op.equalDOF(14, 53,	1)
    op.equalDOF(14, 92,	1)
    op.equalDOF(14, 131, 1)
    op.equalDOF(14, 170, 1)

    op.equalDOF(19, 58,	1)
    op.equalDOF(19, 97,	1)
    op.equalDOF(19, 136, 1)
    op.equalDOF(19, 175, 1)

    op.equalDOF(24, 63,	1)
    op.equalDOF(24, 102, 1)
    op.equalDOF(24, 141, 1)
    op.equalDOF(24, 180, 1)

    op.equalDOF(29, 68,	1)
    op.equalDOF(29, 107, 1)
    op.equalDOF(29, 146, 1)
    op.equalDOF(29, 185, 1)

    op.equalDOF(34, 73,	1)
    op.equalDOF(34, 112, 1)
    op.equalDOF(34, 151, 1)
    op.equalDOF(34, 190, 1)

    op.equalDOF(39, 78,	1)
    op.equalDOF(39, 117, 1)
    op.equalDOF(39, 156, 1)
    op.equalDOF(39, 195, 1)


    # 4th step: Definition Material Hysteretic Behavior

    ## colA8 & colE8
    matID1 = 1
    op.uniaxialMaterial('Pinching4', matID1, 89.96, 0.0003332, 995.14, 0.0088638, 1013.5, 0.1448277, 9.95, 0.2334653, -89.96, -0.0003332, -995.14, -0.0088638, -1013.5, -0.1448277, -9.95, -0.2334653, 
                        0.4, 0.999999, 0.0, 0.4, 0.999999, 0.0, 0.07, 0.05, 0.0, 0.0, 0.99, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 10.0, 'energy')
                        
    ## colB8, colC8, colD8
    matID2 = 2
    op.uniaxialMaterial('Pinching4', matID2, 89.97, 0.0003332, 1290.76, 0.0088401, 1295.5, 0.0439378, 12.91, 0.1911717, -89.97, -0.0003332, -1290.76, -0.0088401, -1295.5, -0.0439378, -12.91, -0.1911717, 
                        0.4, 0.999999, 0.0, 0.4, 0.999999, 0.0, 0.07, 0.05, 0.0, 0.0, 0.99, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 10.0, 'energy')
                        
    ## colA7 & colE7
    matID3 = 3
    op.uniaxialMaterial('Pinching4', matID3, 89.97, 0.0003332, 1008.59, 0.0088114, 1026.65, 0.142554, 10.09, 0.2306683, -89.97, -0.0003332, -1008.59, -0.0088114, -1026.65, -0.142554, -10.09, -0.2306683, 
                        0.4, 0.999999, 0.0, 0.4, 0.999999, 0.0, 0.07, 0.05, 0.0, 0.0, 0.99, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 10.0, 'energy')
                        
    ## colB7, colC7, colD7
    matID4 = 4
    op.uniaxialMaterial('Pinching4', matID4, 89.94, 0.0003331, 1324.54, 0.0089041, 1330.42, 0.0524574, 13.25, 0.1915102, -89.94, -0.0003331, -1324.54, -0.0089041, -1330.42, -0.0524574, -13.25, -0.1915102, 
                        0.4, 0.999999, 0.0, 0.4, 0.999999, 0.0, 0.07, 0.05, 0.0, 0.0, 0.99, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 10.0, 'energy')
                        
    ## colA6 & colE6
    matID5 = 5
    op.uniaxialMaterial('Pinching4', matID5, 89.97, 0.0003332, 1022.35, 0.0088661, 1040.13, 0.1405662, 10.22, 0.2292275, -89.97, -0.0003332, -1022.35, -0.0088661, -1040.13, -0.1405662, -10.22, -0.2292275, 
                        0.4, 0.999999, 0.0, 0.4, 0.999999, 0.0, 0.07, 0.05, 0.0, 0.0, 0.99, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 10.0, 'energy')
                        
    ## colB6, colC6, colD6
    matID6 = 6
    op.uniaxialMaterial('Pinching4', matID6, 89.95, 0.0003332, 1356.78, 0.0088578, 1362.74, 0.0530359, 13.57, 0.1912474, -89.95, -0.0003332, -1356.78, -0.0088578, -1362.74, -0.0530359, -13.57, -0.1912474, 
                        0.4, 0.999999, 0.0, 0.4, 0.999999, 0.0, 0.07, 0.05, 0.0, 0.0, 0.99, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 10.0, 'energy')
                        
    ## colA5 & colE5
    matID7 = 7
    op.uniaxialMaterial('Pinching4', matID7, 90.02, 0.0003334, 821.38, 0.0086246, 840.51, 0.1503276, 8.21, 0.2365736, -89.97, -0.0003332, -820.91, -0.0086045, -840.0, -0.1499769, -8.21, -0.2360216, 
                        0.4, 0.999999, 0.0, 0.4, 0.999999, 0.0, 0.07, 0.05, 0.0, 0.0, 0.99, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 10.0, 'energy')
                        
    ## colB5, colC5, colD5
    matID8 = 8
    op.uniaxialMaterial('Pinching4', matID8, 89.96, 0.0003332, 1002.95, 0.0087031, 1020.83, 0.141176, 10.03, 0.2282067, -89.96, -0.0003332, -1001.73, -0.0086672, -1019.54, -0.1405939, -10.02, -0.2272657, 
                        0.4, 0.999999, 0.0, 0.4, 0.999999, 0.0, 0.07, 0.05, 0.0, 0.0, 0.99, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 10.0, 'energy')
                        
    ## colA4 & colE4
    matID9 = 9
    op.uniaxialMaterial('Pinching4', matID9, 89.98, 0.0003333, 841.75, 0.0085856, 860.58, 0.1480597, 8.42, 0.2339153, -89.99, -0.0003333, -842.59, -0.0085972, -861.44, -0.1482602, -8.43, -0.2342321, 
                        0.4, 0.999999, 0.0, 0.4, 0.999999, 0.0, 0.07, 0.05, 0.0, 0.0, 0.99, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 10.0, 'energy')
                        
    ## colB4, colC4, colD4
    matID10 = 10
    op.uniaxialMaterial('Pinching4', matID10, 90.04, 0.0003335, 1034.96, 0.0086483, 1052.23, 0.1365443, 10.35, 0.2230271, -90.04, -0.0003335, -1033.8, -0.008744, -1051.26, -0.138055, -10.34, -0.2254947, 
                        0.4, 0.999999, 0.0, 0.4, 0.999999, 0.0, 0.07, 0.05, 0.0, 0.0, 0.99, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 10.0, 'energy')
                        
    ## colA3 & colE3
    matID11 = 11
    op.uniaxialMaterial('Pinching4', matID11, 90.01, 0.0003334, 856.46, 0.0086094, 874.97, 0.1457192, 8.56, 0.2318137, -89.97, -0.0003332, -857.64, -0.0086274, -876.19, -0.1460224, -8.58, -0.232296, 
                        0.4, 0.999999, 0.0, 0.4, 0.999999, 0.0, 0.07, 0.05, 0.0, 0.0, 0.99, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 10.0, 'energy')
                        
    ## colB3, colC3, colD3
    matID12 = 12
    op.uniaxialMaterial('Pinching4', matID12, 90.0, 0.0003333, 1061.3, 0.0086897, 1077.95, 0.1320433, 10.61, 0.2189402, -89.95, -0.0003331, -1064.46, -0.0089043, -1081.52, -0.1353041, -10.64, -0.2243469, 
                        0.4, 0.999999, 0.0, 0.4, 0.999999, 0.0, 0.07, 0.05, 0.0, 0.0, 0.99, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 10.0, 'energy')

    ## colA2 & colE2
    matID13 = 13
    op.uniaxialMaterial('Pinching4', matID13, 90.03, 0.0003334, 872.39, 0.0084387, 890.65, 0.1436882, 8.72, 0.2280752, -90.04, -0.0003335, -875.87, -0.0086373, -894.56, -0.1470696, -8.76, -0.2334425, 
                        0.4, 0.999999, 0.0, 0.4, 0.999999, 0.0, 0.07, 0.05, 0.0, 0.0, 0.99, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 10.0, 'energy')
                        
    ## colB2, colC2, colD2
    matID14 = 14
    op.uniaxialMaterial('Pinching4', matID14, 89.99, 0.0003333, 1088.14, 0.0080982, 1104.0, 0.1255709, 10.88, 0.2065526, -89.99, -0.0003333, -1089.46, -0.0088784, -1106.85, -0.1376695, -10.89, -0.2264535, 
                        0.4, 0.999999, 0.0, 0.4, 0.999999, 0.0, 0.07, 0.05, 0.0, 0.0, 0.99, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 10.0, 'energy')
                        
    ## colA1 & colE1
    matID15 = 15
    op.uniaxialMaterial('Pinching4', matID15, 90.01, 0.0003334, 889.44, 0.0086178, 907.88, 0.1452096, 8.89, 0.2313874, -89.97, -0.0003332, -892.59, -0.0086577, -911.12, -0.1458817, -8.93, -0.2324584, 
                        0.4, 0.999999, 0.0, 0.4, 0.999999, 0.0, 0.07, 0.05, 0.0, 0.0, 0.99, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 10.0, 'energy')
                        
    ## colB1, colC1, colD1
    matID16 = 16
    op.uniaxialMaterial('Pinching4', matID16, 90.05, 0.0003335, 1120.0, 0.0091372, 1135.53, 0.1241964, 11.2, 0.2155684, -89.95, -0.0003331, -1122.92, -0.0087694, -1137.83, -0.1191967, -11.23, -0.2068903, 
                        0.4, 0.999999, 0.0, 0.4, 0.999999, 0.0, 0.07, 0.05, 0.0, 0.0, 0.99, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 10.0, 'energy')
                        
                        
    ## beams, stories 5, 6, 7 & 8
    matID17 = 17
    op.uniaxialMaterial('Pinching4', matID17, 44.99, 0.0003332, 263.24, 0.0042947, 273.33, 0.1537552, 2.63, 0.3036405, -45.0, -0.0003333, -342.21, -0.0043781, -352.49, -0.1567391, -3.42, -0.309533, 
                        0.4, 0.999999, 0.0, 0.4, 0.999999, 0.0, 0.07, 0.05, 0.0, 0.0, 0.99, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 10.0, 'energy')
             
    ## beams, stories 1, 2, 3 & 4
    matID18 = 18
    op.uniaxialMaterial('Pinching4', matID18, 44.98, 0.0003332, 414.94, 0.005394, 425.19, 0.1572429, 4.15, 0.3055366, -44.99, -0.0003332, -539.43, -0.0054336, -549.75, -0.1583952, -5.39, -0.3077755, 
                        0.4, 0.999999, 0.0, 0.4, 0.999999, 0.0, 0.07, 0.05, 0.0, 0.0, 0.99, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 10.0, 'energy')
                        
                        
    ## jointA8 & jointE8
    matID19 = 19
    op.uniaxialMaterial('HystereticSM', matID19, 615.77, 0.0002, 751.2, 0.0050023, 751.35, 0.0100045, 7.51, 0.0400181, -615.77, -0.0002, -751.2, -0.0050023, -751.35, -0.0100045, -7.51, -0.0400181, 
                        0.5, 0.20493, 0.0, 0.0, 0.5)

    ## jointB8, jointC8, jointD8
    matID20 = 20
    op.uniaxialMaterial('HystereticSM', matID20, 671.49, 0.0003, 1337.84, 0.0074996, 1338.01, 0.0149992, 13.38, 0.0399728, -671.49, -0.0003, -1337.84, -0.0074996, -1338.01, -0.0149992, -13.38, -0.0399728, 
                        0.5, 0.12548, 0.0, 0.0, 0.5)
                        
                        
    ## jointA7 & jointE7
    matID21 = 21
    op.uniaxialMaterial('HystereticSM', matID21, 265.9, 0.0002, 318.85, 0.0049979, 318.92, 0.0099957, 3.19, 0.0399829, -265.9, -0.0002, -318.85, -0.0049979, -318.92, -0.0099957, -3.19, -0.0399829, 
                        0.5, 0.20849, 0.0, 0.0, 0.5)

    ## jointB7, jointC7, jointD7
    matID22 = 22
    op.uniaxialMaterial('HystereticSM', matID22, 305.29, 0.0003, 567.86, 0.0075011, 567.94, 0.0150022, 5.68, 0.0399808, -305.29, -0.0003, -567.86, -0.0075011, -567.94, -0.0150022, -5.68, -0.0399808, 
                        0.5, 0.13441, 0.0, 0.0, 0.5)
                       
    ## jointA6 & jointE6
    matID23 = 23
    op.uniaxialMaterial('HystereticSM', matID23, 286.28, 0.0002, 338.89, 0.0049985, 338.96, 0.009997, 3.39, 0.0399878, -286.28, -0.0002, -338.89, -0.0049985, -338.96, -0.009997, -3.39, -0.0399878, 
                        0.5, 0.21119, 0.0, 0.0, 0.5)

    ## jointB6, jointC6, jointD6
    matID24 = 24
    op.uniaxialMaterial('HystereticSM', matID24, 340.15, 0.0003, 603.54, 0.0075009, 603.63, 0.0150018, 6.04, 0.0399799, -340.15, -0.0003, -603.54, -0.0075009, -603.63, -0.0150018, -6.04, -0.0399799, 
                         0.5, 0.1409, 0.0, 0.0, 0.5)
                                             
    ## jointA5 & jointE5
    matID25 = 25
    op.uniaxialMaterial('HystereticSM', matID25, 305.3, 0.0002, 357.81, 0.0049979, 357.89, 0.0099959, 3.58, 0.0399835, -305.3, -0.0002, -357.81, -0.0049979, -357.89, -0.0099959, -3.58, -0.0399835, 
                        0.5, 0.21331, 0.0, 0.0, 0.5)

    ## jointB5, jointC5, jointD5
    matID26 = 26
    op.uniaxialMaterial('HystereticSM', matID26, 371.75, 0.0003, 637.23, 0.0074988, 637.32, 0.0149977, 6.37, 0.0399688, -371.75, -0.0003, -637.23, -0.0074988, -637.32, -0.0149977, -6.37, -0.0399688, 
                        0.5, 0.14585, 0.0, 0.0, 0.5)
                        
    ## jointA4 & jointE4
    matID27 = 27
    op.uniaxialMaterial('HystereticSM', matID27, 380.78, 0.0002, 433.57, 0.0049968, 433.67, 0.0099936, 4.34, 0.0399744, -380.78, -0.0002, -433.57, -0.0049968, -433.67, -0.0099936, -4.34, -0.0399744, 
                        0.5, 0.21956, 0.0, 0.0, 0.5)

    ## jointB4, jointC4, jointD4
    matID28 = 28
    op.uniaxialMaterial('HystereticSM', matID28, 400.87, 0.0003, 669.23, 0.0075009, 669.33, 0.0150019, 6.69, 0.03998, -400.87, -0.0003, -669.23, -0.0075009, -669.33, -0.0150019, -6.69, -0.03998, 
                        0.5, 0.14975, 0.0, 0.0, 0.5)
                        
    ## jointA3 & jointE3
    matID29 = 29
    op.uniaxialMaterial('HystereticSM', matID29, 400.77, 0.0002, 453.36, 0.004998, 453.46, 0.0099959, 4.53, 0.0399836, -400.77, -0.0002, -453.36, -0.004998, -453.46, -0.0099959, -4.53, -0.0399836, 
                        0.5, 0.221, 0.0, 0.0, 0.5)

    ## jointB3, jointC3, jointD3
    matID30 = 30
    op.uniaxialMaterial('HystereticSM', matID30, 428.01, 0.0003, 699.76, 0.0075013, 699.87, 0.0150026, 7.0, 0.0399821, -428.01, -0.0003, -699.76, -0.0075013, -699.87, -0.0150026, -7.0, -0.0399821, 
                        0.5, 0.15291, 0.0, 0.0, 0.5)
                        
    ## jointA2 & jointE2
    matID31 = 31
    op.uniaxialMaterial('HystereticSM', matID31, 419.79, 0.0002, 472.31, 0.0050023, 472.41, 0.0100046, 4.72, 0.0400184, -419.79, -0.0002, -472.31, -0.0050023, -472.41, -0.0100046, -4.72, -0.0400184, 
                        0.5, 0.2222, 0.0, 0.0, 0.5)

    ## jointB2, jointC2, jointD2
    matID32 = 32
    op.uniaxialMaterial('HystereticSM', matID32, 453.54, 0.0003, 729.02, 0.0074997, 729.13, 0.0149994, 7.29, 0.0399734, -453.54, -0.0003, -729.02, -0.0074997, -729.13, -0.0149994, -7.29, -0.0399734, 
                        0.5, 0.15553, 0.0, 0.0, 0.5)
                        
    ## jointA1 & jointE1
    matID33 = 33
    op.uniaxialMaterial('HystereticSM', matID33, 485.21, 0.0002, 537.84, 0.0049998, 537.96, 0.0099996, 5.38, 0.0399983, -485.21, -0.0002, -537.84, -0.0049998, -537.96, -0.0099996, -5.38, -0.0399983, 
                        0.5, 0.22553, 0.0, 0.0, 0.5)

    ## jointB1, jointC1, jointD1
    matID34 = 34
    op.uniaxialMaterial('HystereticSM', matID34, 477.69, 0.0003, 757.14, 0.0074986, 757.26, 0.0149972, 7.57, 0.0399676, -477.69, -0.0003, -757.14, -0.0074986, -757.26, -0.0149972, -7.57, -0.0399676, 
                        0.5, 0.15773, 0.0, 0.0, 0.5)
                        
                        
    matIDR = 100
    op.uniaxialMaterial('Elastic', matIDR, 1e12) 


    #5th step: Definition of Element Sections
    # Plastic Hinge Sections
    ## colA8 & colE8                   
    secID1 = 1
    op.section('Uniaxial', secID1, matID1, 'Mz')

    ## colB8, colC8, colD8                  
    secID2 = 2
    op.section('Uniaxial', secID2, matID2, 'Mz')

    ## colA7 & colE7                   
    secID3 = 3
    op.section('Uniaxial', secID3, matID3, 'Mz')

    ## colB7, colC7, colD7                  
    secID4 = 4
    op.section('Uniaxial', secID4, matID4, 'Mz')  
                      
    ## colA6 & colE6                   
    secID5 = 5
    op.section('Uniaxial', secID5, matID5, 'Mz')

    ## colB6, colC6, colD6                  
    secID6 = 6
    op.section('Uniaxial', secID6, matID6, 'Mz')

    ## colA5 & colE5                   
    secID7 = 7
    op.section('Uniaxial', secID7, matID7, 'Mz')

    ## colB5, colC5, colD5                  
    secID8 = 8
    op.section('Uniaxial', secID8, matID8, 'Mz')  
                     
    ## colA4 & colE4                   
    secID9 = 9
    op.section('Uniaxial', secID9, matID9, 'Mz')

    ## colB4, colC4, colD4                  
    secID10 = 10
    op.section('Uniaxial', secID10, matID10, 'Mz')

    ## colA3 & colE3                   
    secID11 = 11
    op.section('Uniaxial', secID11, matID11, 'Mz')

    ## colB3, colC3, colD3                  
    secID12 = 12
    op.section('Uniaxial', secID12, matID12, 'Mz')

    ## colA2 & colE2                   
    secID13 = 13
    op.section('Uniaxial', secID13, matID13, 'Mz')

    ## colB2, colC2, colD2                  
    secID14 = 14
    op.section('Uniaxial', secID14, matID14, 'Mz')

    ## colA1 & colE1                   
    secID15 = 15
    op.section('Uniaxial', secID15, matID15, 'Mz')

    ## colB1, colC1, colD1                  
    secID16 = 16
    op.section('Uniaxial', secID16, matID16, 'Mz')

    ## beams, stories 5, 6, 7 & 8                   
    secID17 = 17
    op.section('Uniaxial', secID17, matID17, 'Mz')

    ## beams, stories 1, 2, 3 & 4                   
    secID18 = 18
    op.section('Uniaxial', secID18, matID18, 'Mz')


    #Elastic Sections
    # Columns
    secID19 = 19 
    op.section('Elastic', secID19, 25000000.0, 0.36, 0.0108)
    #Beams
    secID20 = 20
    op.section('Elastic', secID20, 25000000.0, 0.18, 0.0054)

    # 6th step: Geometric transformation
    geotraf1 = 1
    op.geomTransf('Linear', geotraf1)

    #7th step Definition of Elements
    #Beams 1,2,3,4
    intTag1 = 1
    op.beamIntegration('HingeRadau', intTag1, secID18, 0.33, secID18, 0.33, secID20)
    #Beams 5,6,7,8
    intTag2 = 2
    op.beamIntegration('HingeRadau', intTag2, secID17, 0.33, secID17, 0.33, secID20)

    #Columns A1 & E1
    intTag3 = 3
    op.beamIntegration('HingeRadau', intTag3, secID15, 0.495, secID15, 0.495, secID19)

    #Columns A2 & E2
    intTag4 = 4
    op.beamIntegration('HingeRadau', intTag4, secID13, 0.495, secID13, 0.495, secID19)

    #Columns A3 & E3
    intTag5 = 5
    op.beamIntegration('HingeRadau', intTag5, secID11, 0.495, secID11, 0.495, secID19)

    #Columns A4 & E4
    intTag6 = 6
    op.beamIntegration('HingeRadau', intTag6, secID9, 0.495, secID9, 0.495, secID19)

    #Columns A5 & E5
    intTag7 = 7
    op.beamIntegration('HingeRadau', intTag7, secID7, 0.5544, secID7, 0.5544, secID19)

    #Columns A6 & E6
    intTag8 = 8
    op.beamIntegration('HingeRadau', intTag8, secID5, 0.5544, secID5, 0.5544, secID19)

    #Columns A7 & E7
    intTag9 = 9
    op.beamIntegration('HingeRadau', intTag9, secID3, 0.5544, secID3, 0.5544, secID19)

    #Columns A8 & E8
    intTag10 = 10
    op.beamIntegration('HingeRadau', intTag10, secID1, 0.5544, secID1, 0.5544, secID19)

    #Columns B1, C1, D1 
    intTag11 = 11
    op.beamIntegration('HingeRadau', intTag11, secID16, 0.495, secID16, 0.495, secID19)

    #Columns B2, C2, D2 
    intTag12 = 12
    op.beamIntegration('HingeRadau', intTag12, secID14, 0.495, secID14, 0.495, secID19)

    #Columns B3, C3, D3 
    intTag13 = 13
    op.beamIntegration('HingeRadau', intTag13, secID12, 0.495, secID12, 0.495, secID19)

    #Columns B4, C4, D4 
    intTag14 = 14
    op.beamIntegration('HingeRadau', intTag14, secID10, 0.495, secID10, 0.495, secID19)

    #Columns B5, C5, D5 
    intTag15 = 15
    op.beamIntegration('HingeRadau', intTag15, secID8, 0.495, secID8, 0.495, secID19)

    #Columns B6, C6, D6 
    intTag16 = 16
    op.beamIntegration('HingeRadau', intTag16, secID6, 0.5544, secID6, 0.5544, secID19)

    #Columns B7, C7, D7 
    intTag17 = 17
    op.beamIntegration('HingeRadau', intTag17, secID4, 0.5544, secID4, 0.5544, secID19)

    #Columns B8, C8, D8 
    intTag18 = 18
    op.beamIntegration('HingeRadau', intTag18, secID2, 0.5544, secID2, 0.5544, secID19)


    #Columns
    Ar = 0.36*10000
    Ir = 0.0108*10000
    op.element('forceBeamColumn', 1, 1, 2, geotraf1, intTag1, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 2, 2, 3 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('zeroLength', 3, 3, 4, '-mat', matIDR, matIDR, matID33, '-dir', 1, 2, 3) #Joint
    op.element('zeroLength', 4, 4, 5, '-mat', matIDR, matIDR, matID33, '-dir', 1, 2, 3) #Joint
    op.element('elasticBeamColumn', 5, 5, 6 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('forceBeamColumn', 6, 6, 7, geotraf1, intTag4, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 7, 7, 8 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('zeroLength', 8, 8, 9, '-mat', matIDR, matIDR, matID31, '-dir', 1, 2, 3) #Joint
    op.element('zeroLength', 9, 9, 10, '-mat', matIDR, matIDR, matID31, '-dir', 1, 2, 3) #Joint
    op.element('elasticBeamColumn', 10, 10, 11 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('forceBeamColumn', 11, 11, 12, geotraf1, intTag5, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 12, 12, 13 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('zeroLength', 13, 13, 14, '-mat', matIDR, matIDR, matID29, '-dir', 1, 2, 3) #Joint
    op.element('zeroLength', 14, 14, 15, '-mat', matIDR, matIDR, matID29, '-dir', 1, 2, 3) #Joint
    op.element('elasticBeamColumn', 15, 15, 16 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('forceBeamColumn', 16, 16, 17, geotraf1, intTag6, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 17, 17, 18 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('zeroLength', 18, 18, 19, '-mat', matIDR, matIDR, matID27, '-dir', 1, 2, 3) #Joint
    op.element('zeroLength', 19, 19, 20, '-mat', matIDR, matIDR, matID27, '-dir', 1, 2, 3) #Joint
    op.element('elasticBeamColumn', 20, 20, 21 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('forceBeamColumn', 21, 21, 22, geotraf1, intTag7, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 22, 22, 23 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('zeroLength', 23, 23, 24, '-mat', matIDR, matIDR, matID25, '-dir', 1, 2, 3) #Joint
    op.element('zeroLength', 24, 24, 25, '-mat', matIDR, matIDR, matID25, '-dir', 1, 2, 3) #Joint
    op.element('elasticBeamColumn', 25, 25, 26 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('forceBeamColumn', 26, 26, 27, geotraf1, intTag8, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 27, 27, 28 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('zeroLength', 28, 28, 29, '-mat', matIDR, matIDR, matID23, '-dir', 1, 2, 3) #Joint  
    op.element('zeroLength', 29, 29, 30, '-mat', matIDR, matIDR, matID23, '-dir', 1, 2, 3) #Joint 
    op.element('elasticBeamColumn', 30, 30, 31 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('forceBeamColumn', 31, 31, 32, geotraf1, intTag9, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 32, 32, 33 , Ar, 25000000.0, Ir, geotraf1)   #rigid    
    op.element('zeroLength', 33, 33, 34, '-mat', matIDR, matIDR, matID21, '-dir', 1, 2, 3) #Joint  
    op.element('zeroLength', 34, 34, 35, '-mat', matIDR, matIDR, matID21, '-dir', 1, 2, 3) #Joint  
    op.element('elasticBeamColumn', 35, 35, 36 , Ar, 25000000.0, Ir, geotraf1)   #rigid  
    op.element('forceBeamColumn', 36, 36, 37, geotraf1, intTag10, '-iter', 100, 1e-12) #Column  
    op.element('elasticBeamColumn', 37, 37, 38 , Ar, 25000000.0, Ir, geotraf1)   #rigid    
    op.element('zeroLength', 38, 38, 39, '-mat', matIDR, matIDR, matID19, '-dir', 1, 2, 3) #Joint 


    op.element('forceBeamColumn', 39, 40, 41, geotraf1, intTag11, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 40, 41, 42 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('zeroLength', 41, 42, 43, '-mat', matIDR, matIDR, matID34, '-dir', 1, 2, 3) #Joint
    op.element('zeroLength', 42, 43, 44, '-mat', matIDR, matIDR, matID34, '-dir', 1, 2, 3) #Joint
    op.element('elasticBeamColumn', 43, 44, 45 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('forceBeamColumn', 44, 45, 46, geotraf1, intTag12, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 45, 46, 47 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('zeroLength', 46, 47, 48, '-mat', matIDR, matIDR, matID32, '-dir', 1, 2, 3) #Joint
    op.element('zeroLength', 47, 48, 49, '-mat', matIDR, matIDR, matID32, '-dir', 1, 2, 3) #Joint
    op.element('elasticBeamColumn', 48, 49, 50 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('forceBeamColumn', 49, 50, 51, geotraf1, intTag13, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 50, 51, 52 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('zeroLength', 51, 52, 53, '-mat', matIDR, matIDR, matID30, '-dir', 1, 2, 3) #Joint
    op.element('zeroLength', 52, 53, 54, '-mat', matIDR, matIDR, matID30, '-dir', 1, 2, 3) #Joint
    op.element('elasticBeamColumn', 53, 54, 55 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('forceBeamColumn', 54, 55, 56, geotraf1, intTag14, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 55, 56, 57 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('zeroLength', 56, 57, 58, '-mat', matIDR, matIDR, matID28, '-dir', 1, 2, 3) #Joint
    op.element('zeroLength', 57, 58, 59, '-mat', matIDR, matIDR, matID28, '-dir', 1, 2, 3) #Joint
    op.element('elasticBeamColumn', 58, 59, 60 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('forceBeamColumn', 59, 60, 61, geotraf1, intTag15, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 60, 61, 62 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('zeroLength', 61, 62, 63, '-mat', matIDR, matIDR, matID26, '-dir', 1, 2, 3) #Joint
    op.element('zeroLength', 62, 63, 64, '-mat', matIDR, matIDR, matID26, '-dir', 1, 2, 3) #Joint
    op.element('elasticBeamColumn', 63, 64, 65 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('forceBeamColumn', 64, 65, 66, geotraf1, intTag16, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 65, 66, 67 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('zeroLength', 66, 67, 68, '-mat', matIDR, matIDR, matID24, '-dir', 1, 2, 3) #Joint  
    op.element('zeroLength', 67, 68, 69, '-mat', matIDR, matIDR, matID24, '-dir', 1, 2, 3) #Joint 
    op.element('elasticBeamColumn', 68, 69, 70 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('forceBeamColumn', 69, 70, 71, geotraf1, intTag17, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 70, 71, 72 , Ar, 25000000.0, Ir, geotraf1)   #rigid    
    op.element('zeroLength', 71, 72, 73, '-mat', matIDR, matIDR, matID22, '-dir', 1, 2, 3) #Joint  
    op.element('zeroLength', 72, 73, 74, '-mat', matIDR, matIDR, matID22, '-dir', 1, 2, 3) #Joint  
    op.element('elasticBeamColumn', 73, 74, 75 , Ar, 25000000.0, Ir, geotraf1)   #rigid  
    op.element('forceBeamColumn', 74, 75, 76, geotraf1, intTag18, '-iter', 100, 1e-12) #Column  
    op.element('elasticBeamColumn', 75, 76, 77 , Ar, 25000000.0, Ir, geotraf1)   #rigid    
    op.element('zeroLength', 76, 77, 78, '-mat', matIDR, matIDR, matID20, '-dir', 1, 2, 3) #Joint 


    op.element('forceBeamColumn', 77, 79, 80, geotraf1, intTag11, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 78, 80, 81 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('zeroLength', 79, 81, 82, '-mat', matIDR, matIDR, matID34, '-dir', 1, 2, 3) #Joint
    op.element('zeroLength', 80, 82, 83, '-mat', matIDR, matIDR, matID34, '-dir', 1, 2, 3) #Joint
    op.element('elasticBeamColumn', 81, 83, 84 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('forceBeamColumn', 82, 84, 85, geotraf1, intTag12, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 83, 85, 86 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('zeroLength', 84, 86, 87, '-mat', matIDR, matIDR, matID32, '-dir', 1, 2, 3) #Joint
    op.element('zeroLength', 85, 87, 88, '-mat', matIDR, matIDR, matID32, '-dir', 1, 2, 3) #Joint
    op.element('elasticBeamColumn', 86, 88, 89 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('forceBeamColumn', 87, 89, 90, geotraf1, intTag13, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 88, 90, 91 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('zeroLength', 89, 91, 92, '-mat', matIDR, matIDR, matID30, '-dir', 1, 2, 3) #Joint
    op.element('zeroLength', 90, 92, 93, '-mat', matIDR, matIDR, matID30, '-dir', 1, 2, 3) #Joint
    op.element('elasticBeamColumn', 91, 93, 94 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('forceBeamColumn', 92, 94, 95, geotraf1, intTag14, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 93, 95, 96 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('zeroLength', 94, 96, 97, '-mat', matIDR, matIDR, matID28, '-dir', 1, 2, 3) #Joint
    op.element('zeroLength', 95, 97, 98, '-mat', matIDR, matIDR, matID28, '-dir', 1, 2, 3) #Joint
    op.element('elasticBeamColumn', 96, 98, 99 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('forceBeamColumn', 97, 99, 100, geotraf1, intTag15, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 98, 100, 101 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('zeroLength', 99, 101, 102, '-mat', matIDR, matIDR, matID26, '-dir', 1, 2, 3) #Joint
    op.element('zeroLength', 100, 102, 103, '-mat', matIDR, matIDR, matID26, '-dir', 1, 2, 3) #Joint
    op.element('elasticBeamColumn', 101, 103, 104 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('forceBeamColumn', 102, 104, 105, geotraf1, intTag16, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 103, 105, 106 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('zeroLength', 104, 106, 107, '-mat', matIDR, matIDR, matID24, '-dir', 1, 2, 3) #Joint  
    op.element('zeroLength', 105, 107, 108, '-mat', matIDR, matIDR, matID24, '-dir', 1, 2, 3) #Joint 
    op.element('elasticBeamColumn', 106, 108, 109 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('forceBeamColumn', 107, 109, 110, geotraf1, intTag17, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 108, 110, 111 , Ar, 25000000.0, Ir, geotraf1)   #rigid    
    op.element('zeroLength', 109, 111, 112, '-mat', matIDR, matIDR, matID22, '-dir', 1, 2, 3) #Joint  
    op.element('zeroLength', 110, 112, 113, '-mat', matIDR, matIDR, matID22, '-dir', 1, 2, 3) #Joint  
    op.element('elasticBeamColumn', 111, 113, 114 , Ar, 25000000.0, Ir, geotraf1)   #rigid  
    op.element('forceBeamColumn', 112, 114, 115, geotraf1, intTag18, '-iter', 100, 1e-12) #Column  
    op.element('elasticBeamColumn', 113, 115, 116 , Ar, 25000000.0, Ir, geotraf1)   #rigid    
    op.element('zeroLength', 114, 116, 117, '-mat', matIDR, matIDR, matID20, '-dir', 1, 2, 3) #Joint 



    op.element('forceBeamColumn', 115, 118, 119, geotraf1, intTag11, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 116, 119, 120 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('zeroLength', 117, 120, 121, '-mat', matIDR, matIDR, matID34, '-dir', 1, 2, 3) #Joint
    op.element('zeroLength', 118, 121, 122, '-mat', matIDR, matIDR, matID34, '-dir', 1, 2, 3) #Joint
    op.element('elasticBeamColumn', 119, 122, 123 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('forceBeamColumn', 120, 123, 124, geotraf1, intTag12, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 121, 124, 125 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('zeroLength', 122, 125, 126, '-mat', matIDR, matIDR, matID32, '-dir', 1, 2, 3) #Joint
    op.element('zeroLength', 123, 126, 127, '-mat', matIDR, matIDR, matID32, '-dir', 1, 2, 3) #Joint
    op.element('elasticBeamColumn', 124, 127, 128 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('forceBeamColumn', 125, 128, 129, geotraf1, intTag13, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 126, 129, 130 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('zeroLength', 127, 130, 131, '-mat', matIDR, matIDR, matID30, '-dir', 1, 2, 3) #Joint
    op.element('zeroLength', 128, 131, 132, '-mat', matIDR, matIDR, matID30, '-dir', 1, 2, 3) #Joint
    op.element('elasticBeamColumn', 129, 132, 133 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('forceBeamColumn', 130, 133, 134, geotraf1, intTag14, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 131, 134, 135 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('zeroLength', 132, 135, 136, '-mat', matIDR, matIDR, matID28, '-dir', 1, 2, 3) #Joint
    op.element('zeroLength', 133, 136, 137, '-mat', matIDR, matIDR, matID28, '-dir', 1, 2, 3) #Joint
    op.element('elasticBeamColumn', 134, 137, 138 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('forceBeamColumn', 135, 138, 139, geotraf1, intTag15, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 136, 139, 140 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('zeroLength', 137, 140, 141, '-mat', matIDR, matIDR, matID26, '-dir', 1, 2, 3) #Joint
    op.element('zeroLength', 138, 141, 142, '-mat', matIDR, matIDR, matID26, '-dir', 1, 2, 3) #Joint
    op.element('elasticBeamColumn', 139, 142, 143 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('forceBeamColumn', 140, 143, 144, geotraf1, intTag16, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 141, 144, 145 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('zeroLength', 142, 145, 146, '-mat', matIDR, matIDR, matID24, '-dir', 1, 2, 3) #Joint  
    op.element('zeroLength', 143, 146, 147, '-mat', matIDR, matIDR, matID24, '-dir', 1, 2, 3) #Joint 
    op.element('elasticBeamColumn', 144, 147, 148 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('forceBeamColumn', 145, 148, 149, geotraf1, intTag17, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 146, 149, 150 , Ar, 25000000.0, Ir, geotraf1)   #rigid    
    op.element('zeroLength', 147, 150, 151, '-mat', matIDR, matIDR, matID22, '-dir', 1, 2, 3) #Joint  
    op.element('zeroLength', 148, 151, 152, '-mat', matIDR, matIDR, matID22, '-dir', 1, 2, 3) #Joint  
    op.element('elasticBeamColumn', 149, 152, 153 , Ar, 25000000.0, Ir, geotraf1)   #rigid  
    op.element('forceBeamColumn', 150, 153, 154, geotraf1, intTag18, '-iter', 100, 1e-12) #Column  
    op.element('elasticBeamColumn', 151, 154, 155 , Ar, 25000000.0, Ir, geotraf1)   #rigid    
    op.element('zeroLength', 152, 155, 156, '-mat', matIDR, matIDR, matID20, '-dir', 1, 2, 3) #Joint  


    op.element('forceBeamColumn', 153, 157, 158, geotraf1, intTag1, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 154, 158, 159 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('zeroLength', 155, 159, 160, '-mat', matIDR, matIDR, matID33, '-dir', 1, 2, 3) #Joint
    op.element('zeroLength', 156, 160, 161, '-mat', matIDR, matIDR, matID33, '-dir', 1, 2, 3) #Joint
    op.element('elasticBeamColumn', 157, 161, 162 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('forceBeamColumn', 158, 162, 163, geotraf1, intTag4, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 159, 163, 164 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('zeroLength', 160, 164, 165, '-mat', matIDR, matIDR, matID31, '-dir', 1, 2, 3) #Joint
    op.element('zeroLength', 161, 165, 166, '-mat', matIDR, matIDR, matID31, '-dir', 1, 2, 3) #Joint
    op.element('elasticBeamColumn', 162, 166, 167 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('forceBeamColumn', 163, 167, 168, geotraf1, intTag5, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 164, 168, 169 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('zeroLength', 165, 169, 170, '-mat', matIDR, matIDR, matID29, '-dir', 1, 2, 3) #Joint
    op.element('zeroLength', 166, 170, 171, '-mat', matIDR, matIDR, matID29, '-dir', 1, 2, 3) #Joint
    op.element('elasticBeamColumn', 167, 171, 172 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('forceBeamColumn', 168, 172, 173, geotraf1, intTag6, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 169, 173, 174 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('zeroLength', 170, 174, 175, '-mat', matIDR, matIDR, matID27, '-dir', 1, 2, 3) #Joint
    op.element('zeroLength', 171, 175, 176, '-mat', matIDR, matIDR, matID27, '-dir', 1, 2, 3) #Joint
    op.element('elasticBeamColumn', 172, 176, 177 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('forceBeamColumn', 173, 177, 178, geotraf1, intTag7, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 174, 178, 179 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('zeroLength', 175, 179, 180, '-mat', matIDR, matIDR, matID25, '-dir', 1, 2, 3) #Joint
    op.element('zeroLength', 176, 180, 181, '-mat', matIDR, matIDR, matID25, '-dir', 1, 2, 3) #Joint
    op.element('elasticBeamColumn', 177, 181, 182 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('forceBeamColumn', 178, 182, 183, geotraf1, intTag8, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 179, 183, 184 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('zeroLength', 180, 184, 185, '-mat', matIDR, matIDR, matID23, '-dir', 1, 2, 3) #Joint  
    op.element('zeroLength', 181, 185, 186, '-mat', matIDR, matIDR, matID23, '-dir', 1, 2, 3) #Joint 
    op.element('elasticBeamColumn', 182, 186, 187 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('forceBeamColumn', 183, 187, 188, geotraf1, intTag9, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 184, 188, 189 , Ar, 25000000.0, Ir, geotraf1)   #rigid    
    op.element('zeroLength', 185, 189, 190, '-mat', matIDR, matIDR, matID21, '-dir', 1, 2, 3) #Joint  
    op.element('zeroLength', 186, 190, 191, '-mat', matIDR, matIDR, matID21, '-dir', 1, 2, 3) #Joint  
    op.element('elasticBeamColumn', 187, 191, 192 , Ar, 25000000.0, Ir, geotraf1)   #rigid  
    op.element('forceBeamColumn', 188, 192, 193, geotraf1, intTag10, '-iter', 100, 1e-12) #Column  
    op.element('elasticBeamColumn', 189, 193, 194 , Ar, 25000000.0, Ir, geotraf1)   #rigid    
    op.element('zeroLength', 190, 194, 195, '-mat', matIDR, matIDR, matID19, '-dir', 1, 2, 3) #Joint  


    #Beams
    #1st story

    op.element('elasticBeamColumn', 191, 4, 196 , Ar, 25000000.0, Ir, geotraf1)
    op.element('forceBeamColumn', 192, 196, 197, geotraf1, intTag1, '-iter', 1000, 1e-12) #Beam
    op.element('elasticBeamColumn', 193, 197, 43 , Ar, 25000000.0, Ir, geotraf1)
    op.element('elasticBeamColumn', 194, 43, 198 , Ar, 25000000.0, Ir, geotraf1)
    op.element('forceBeamColumn', 195, 198, 199, geotraf1, intTag1, '-iter', 1000, 1e-12) #Beam
    op.element('elasticBeamColumn', 196, 199, 82 , Ar, 25000000.0, Ir, geotraf1)
    op.element('elasticBeamColumn', 197, 82, 200 , Ar, 25000000.0, Ir, geotraf1)
    op.element('forceBeamColumn', 198, 200, 201, geotraf1, intTag1, '-iter', 1000, 1e-12) #Beam
    op.element('elasticBeamColumn', 199, 201, 121 , Ar, 25000000.0, Ir, geotraf1)
    op.element('elasticBeamColumn', 200, 121, 202 , Ar, 25000000.0, Ir, geotraf1)
    op.element('forceBeamColumn', 201, 202, 203, geotraf1, intTag1, '-iter', 1000, 1e-12) #Beam
    op.element('elasticBeamColumn', 202, 203, 160 , Ar, 25000000.0, Ir, geotraf1)


    #2nd story

    op.element('elasticBeamColumn', 203, 9, 204 , Ar, 25000000.0, Ir, geotraf1)
    op.element('forceBeamColumn', 204, 204, 205, geotraf1, intTag1, '-iter', 1000, 1e-12) #Beam
    op.element('elasticBeamColumn', 205, 205, 48 , Ar, 25000000.0, Ir, geotraf1)
    op.element('elasticBeamColumn', 206, 48, 206 , Ar, 25000000.0, Ir, geotraf1)
    op.element('forceBeamColumn', 207, 206, 207, geotraf1, intTag1, '-iter', 1000, 1e-12) #Beam
    op.element('elasticBeamColumn', 208, 207, 87 , Ar, 25000000.0, Ir, geotraf1)
    op.element('elasticBeamColumn', 209, 87, 208 , Ar, 25000000.0, Ir, geotraf1)
    op.element('forceBeamColumn', 210, 208, 209, geotraf1, intTag1, '-iter', 1000, 1e-12) #Beam
    op.element('elasticBeamColumn', 211, 209, 126 , Ar, 25000000.0, Ir, geotraf1)
    op.element('elasticBeamColumn', 212, 126, 210 , Ar, 25000000.0, Ir, geotraf1)
    op.element('forceBeamColumn', 213, 210, 211, geotraf1, intTag1, '-iter', 1000, 1e-12) #Beam
    op.element('elasticBeamColumn', 214, 211, 165 , Ar, 25000000.0, Ir, geotraf1)


    #3rd story

    op.element('elasticBeamColumn', 215, 14, 212 , Ar, 25000000.0, Ir, geotraf1)
    op.element('forceBeamColumn', 216, 212, 213, geotraf1, intTag1, '-iter', 1000, 1e-12) #Beam
    op.element('elasticBeamColumn', 217, 213, 53 , Ar, 25000000.0, Ir, geotraf1)
    op.element('elasticBeamColumn', 218, 53, 214 , Ar, 25000000.0, Ir, geotraf1)
    op.element('forceBeamColumn', 219, 214, 215, geotraf1, intTag1, '-iter', 1000, 1e-12) #Beam
    op.element('elasticBeamColumn', 220, 215, 92 , Ar, 25000000.0, Ir, geotraf1)
    op.element('elasticBeamColumn', 221, 92, 216 , Ar, 25000000.0, Ir, geotraf1)
    op.element('forceBeamColumn', 222, 216, 217, geotraf1, intTag1, '-iter', 1000, 1e-12) #Beam
    op.element('elasticBeamColumn', 223, 217, 131 , Ar, 25000000.0, Ir, geotraf1)
    op.element('elasticBeamColumn', 224, 131, 218 , Ar, 25000000.0, Ir, geotraf1)
    op.element('forceBeamColumn', 225, 218, 219, geotraf1, intTag1, '-iter', 1000, 1e-12) #Beam
    op.element('elasticBeamColumn', 226, 219, 170 , Ar, 25000000.0, Ir, geotraf1)


    #4th story

    op.element('elasticBeamColumn', 227, 19, 220 , Ar, 25000000.0, Ir, geotraf1)
    op.element('forceBeamColumn', 228, 220, 221, geotraf1, intTag1, '-iter', 1000, 1e-12) #Beam
    op.element('elasticBeamColumn', 229, 221, 58 , Ar, 25000000.0, Ir, geotraf1)
    op.element('elasticBeamColumn', 230, 58, 222 , Ar, 25000000.0, Ir, geotraf1)
    op.element('forceBeamColumn', 231, 222, 223, geotraf1, intTag1, '-iter', 1000, 1e-12) #Beam
    op.element('elasticBeamColumn', 232, 223, 97 , Ar, 25000000.0, Ir, geotraf1)
    op.element('elasticBeamColumn', 233, 97, 224 , Ar, 25000000.0, Ir, geotraf1)
    op.element('forceBeamColumn', 234, 224, 225, geotraf1, intTag1, '-iter', 1000, 1e-12) #Beam
    op.element('elasticBeamColumn', 235, 225, 136 , Ar, 25000000.0, Ir, geotraf1)
    op.element('elasticBeamColumn', 236, 136, 226 , Ar, 25000000.0, Ir, geotraf1)
    op.element('forceBeamColumn', 237, 226, 227, geotraf1, intTag1, '-iter', 1000, 1e-12) #Beam
    op.element('elasticBeamColumn', 238, 227, 175 , Ar, 25000000.0, Ir, geotraf1)


    #5th story

    op.element('elasticBeamColumn', 239, 24, 228 , Ar, 25000000.0, Ir, geotraf1)
    op.element('forceBeamColumn', 240, 228, 229, geotraf1, intTag2, '-iter', 1000, 1e-12) #Beam
    op.element('elasticBeamColumn', 241, 229, 63 , Ar, 25000000.0, Ir, geotraf1)
    op.element('elasticBeamColumn', 242, 63, 230 , Ar, 25000000.0, Ir, geotraf1)
    op.element('forceBeamColumn', 243, 230, 231, geotraf1, intTag2, '-iter', 1000, 1e-12) #Beam
    op.element('elasticBeamColumn', 244, 231, 102 , Ar, 25000000.0, Ir, geotraf1)
    op.element('elasticBeamColumn', 245, 102, 232 , Ar, 25000000.0, Ir, geotraf1)
    op.element('forceBeamColumn', 246, 232, 233, geotraf1, intTag2, '-iter', 1000, 1e-12) #Beam
    op.element('elasticBeamColumn', 247, 233, 141 , Ar, 25000000.0, Ir, geotraf1)
    op.element('elasticBeamColumn', 248, 141, 234 , Ar, 25000000.0, Ir, geotraf1)
    op.element('forceBeamColumn', 249, 234, 235, geotraf1, intTag2, '-iter', 1000, 1e-12) #Beam
    op.element('elasticBeamColumn', 250, 235, 180 , Ar, 25000000.0, Ir, geotraf1)


    #6th story

    op.element('elasticBeamColumn', 251, 29, 236 , Ar, 25000000.0, Ir, geotraf1)
    op.element('forceBeamColumn', 252, 236, 237, geotraf1, intTag2, '-iter', 1000, 1e-12) #Beam
    op.element('elasticBeamColumn', 253, 237, 68 , Ar, 25000000.0, Ir, geotraf1)
    op.element('elasticBeamColumn', 254, 68, 238 , Ar, 25000000.0, Ir, geotraf1)
    op.element('forceBeamColumn', 255, 238, 239, geotraf1, intTag2, '-iter', 1000, 1e-12) #Beam
    op.element('elasticBeamColumn', 256, 239, 107 , Ar, 25000000.0, Ir, geotraf1)
    op.element('elasticBeamColumn', 257, 107, 240 , Ar, 25000000.0, Ir, geotraf1)
    op.element('forceBeamColumn', 258, 240, 241, geotraf1, intTag2, '-iter', 1000, 1e-12) #Beam
    op.element('elasticBeamColumn', 259, 241, 146 , Ar, 25000000.0, Ir, geotraf1)
    op.element('elasticBeamColumn', 260, 146, 242 , Ar, 25000000.0, Ir, geotraf1)
    op.element('forceBeamColumn', 261, 242, 243, geotraf1, intTag2, '-iter', 1000, 1e-12) #Beam
    op.element('elasticBeamColumn', 262, 243, 185 , Ar, 25000000.0, Ir, geotraf1)

    #7th story

    op.element('elasticBeamColumn', 263, 34, 244 , Ar, 25000000.0, Ir, geotraf1)
    op.element('forceBeamColumn', 264, 244, 245, geotraf1, intTag2, '-iter', 1000, 1e-12) #Beam
    op.element('elasticBeamColumn', 265, 245, 73 , Ar, 25000000.0, Ir, geotraf1)
    op.element('elasticBeamColumn', 266, 73, 246 , Ar, 25000000.0, Ir, geotraf1)
    op.element('forceBeamColumn', 267, 246, 247, geotraf1, intTag2, '-iter', 1000, 1e-12) #Beam
    op.element('elasticBeamColumn', 268, 247, 112 , Ar, 25000000.0, Ir, geotraf1)
    op.element('elasticBeamColumn', 269, 112, 248 , Ar, 25000000.0, Ir, geotraf1)
    op.element('forceBeamColumn', 270, 248, 249, geotraf1, intTag2, '-iter', 1000, 1e-12) #Beam
    op.element('elasticBeamColumn', 271, 249, 151 , Ar, 25000000.0, Ir, geotraf1)
    op.element('elasticBeamColumn', 272, 151, 250 , Ar, 25000000.0, Ir, geotraf1)
    op.element('forceBeamColumn', 273, 250, 251, geotraf1, intTag2, '-iter', 1000, 1e-12) #Beam
    op.element('elasticBeamColumn', 274, 251, 190 , Ar, 25000000.0, Ir, geotraf1)


    #8th story

    op.element('elasticBeamColumn', 275, 39, 252 , Ar, 25000000.0, Ir, geotraf1)
    op.element('forceBeamColumn', 276, 252, 253, geotraf1, intTag2, '-iter', 1000, 1e-12) #Beam
    op.element('elasticBeamColumn', 277, 253, 78 , Ar, 25000000.0, Ir, geotraf1)
    op.element('elasticBeamColumn', 278, 78, 254 , Ar, 25000000.0, Ir, geotraf1)
    op.element('forceBeamColumn', 279, 254, 255, geotraf1, intTag2, '-iter', 1000, 1e-12) #Beam
    op.element('elasticBeamColumn', 280, 255, 117 , Ar, 25000000.0, Ir, geotraf1)
    op.element('elasticBeamColumn', 281, 117, 256 , Ar, 25000000.0, Ir, geotraf1)
    op.element('forceBeamColumn', 282, 256, 257, geotraf1, intTag2, '-iter', 1000, 1e-12) #Beam
    op.element('elasticBeamColumn', 283, 257, 156 , Ar, 25000000.0, Ir, geotraf1)
    op.element('elasticBeamColumn', 284, 156, 258 , Ar, 25000000.0, Ir, geotraf1)
    op.element('forceBeamColumn', 285, 258, 259, geotraf1, intTag2, '-iter', 1000, 1e-12) #Beam
    op.element('elasticBeamColumn', 286, 259, 195 , Ar, 25000000.0, Ir, geotraf1)



    op.element('zeroLength', 287, 3, 5,   '-mat', matIDR, matIDR, '-dir', 2, 3)
    op.element('zeroLength', 288, 8, 10, '-mat', matIDR, matIDR, '-dir', 2, 3)
    op.element('zeroLength', 289, 13, 15, '-mat', matIDR, matIDR, '-dir', 2, 3)
    op.element('zeroLength', 290, 18, 20, '-mat', matIDR, matIDR, '-dir', 2, 3)
    op.element('zeroLength', 291, 23, 25, '-mat', matIDR, matIDR, '-dir', 2, 3)
    op.element('zeroLength', 292, 28, 30, '-mat', matIDR, matIDR, '-dir', 2, 3)
    op.element('zeroLength', 293, 33, 35, '-mat', matIDR, matIDR, '-dir', 2, 3)

    op.element('zeroLength', 294, 42, 44, '-mat', matIDR, matIDR, '-dir', 2, 3)
    op.element('zeroLength', 295, 47, 49, '-mat', matIDR, matIDR, '-dir', 2, 3)
    op.element('zeroLength', 296, 52, 54, '-mat', matIDR, matIDR, '-dir', 2, 3)
    op.element('zeroLength', 297, 57, 59, '-mat', matIDR, matIDR, '-dir', 2, 3)
    op.element('zeroLength', 298, 62, 64, '-mat', matIDR, matIDR, '-dir', 2, 3)
    op.element('zeroLength', 299, 67, 69, '-mat', matIDR, matIDR, '-dir', 2, 3)
    op.element('zeroLength', 300, 72, 74, '-mat', matIDR, matIDR, '-dir', 2, 3)

    op.element('zeroLength', 301, 81, 83, '-mat', matIDR, matIDR, '-dir', 2, 3)
    op.element('zeroLength', 302, 86, 88, '-mat', matIDR, matIDR, '-dir', 2, 3)
    op.element('zeroLength', 303, 91, 93, '-mat', matIDR, matIDR, '-dir', 2, 3)
    op.element('zeroLength', 304, 96, 98, '-mat', matIDR, matIDR, '-dir', 2, 3)
    op.element('zeroLength', 305, 101, 103, '-mat', matIDR, matIDR, '-dir', 2, 3)
    op.element('zeroLength', 306, 106, 108, '-mat', matIDR, matIDR, '-dir', 2, 3)
    op.element('zeroLength', 307, 111, 113, '-mat', matIDR, matIDR, '-dir', 2, 3)

    op.element('zeroLength', 308, 120, 122, '-mat', matIDR, matIDR, '-dir', 2, 3)
    op.element('zeroLength', 309, 125, 127, '-mat', matIDR, matIDR, '-dir', 2, 3)
    op.element('zeroLength', 310, 130, 132, '-mat', matIDR, matIDR, '-dir', 2, 3)
    op.element('zeroLength', 311, 135, 137, '-mat', matIDR, matIDR, '-dir', 2, 3)
    op.element('zeroLength', 312, 140, 142, '-mat', matIDR, matIDR, '-dir', 2, 3)
    op.element('zeroLength', 313, 145, 147, '-mat', matIDR, matIDR, '-dir', 2, 3)
    op.element('zeroLength', 314, 150, 152, '-mat', matIDR, matIDR, '-dir', 2, 3)

    op.element('zeroLength', 315, 159, 161, '-mat', matIDR, matIDR, '-dir', 2, 3)
    op.element('zeroLength', 316, 164, 166, '-mat', matIDR, matIDR, '-dir', 2, 3)
    op.element('zeroLength', 317, 169, 171, '-mat', matIDR, matIDR, '-dir', 2, 3)
    op.element('zeroLength', 318, 174, 176, '-mat', matIDR, matIDR, '-dir', 2, 3)
    op.element('zeroLength', 319, 179, 181, '-mat', matIDR, matIDR, '-dir', 2, 3)
    op.element('zeroLength', 320, 184, 186, '-mat', matIDR, matIDR, '-dir', 2, 3)
    op.element('zeroLength', 321, 189, 191, '-mat', matIDR, matIDR, '-dir', 2, 3)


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
    op.load(34, 0, Wext, 0)
    op.load(39, 0, Wext, 0)

    op.load(43, 0,  Wint, 0)
    op.load(48, 0, Wint, 0)
    op.load(53, 0,  Wint, 0)
    op.load(58, 0, Wint, 0)
    op.load(63, 0,  Wint, 0)
    op.load(68, 0, Wint, 0)
    op.load(73, 0,  Wint, 0)
    op.load(78, 0, Wint, 0)

    op.load(82, 0,  Wint, 0)
    op.load(87, 0, Wint, 0)
    op.load(92, 0,  Wint, 0)
    op.load(97, 0, Wint, 0)
    op.load(102, 0,  Wint, 0)
    op.load(107, 0, Wint, 0)
    op.load(112, 0,  Wint, 0)
    op.load(117, 0, Wint, 0)

    op.load(121, 0,  Wint, 0)
    op.load(126, 0, Wint, 0)
    op.load(131, 0,  Wint, 0)
    op.load(136, 0, Wint, 0)
    op.load(141, 0,  Wint, 0)
    op.load(146, 0, Wint, 0)
    op.load(151, 0,  Wint, 0)
    op.load(156, 0, Wint, 0)

    op.load(160, 0,  Wext, 0)
    op.load(165, 0,  Wext, 0)
    op.load(170, 0,  Wext, 0)
    op.load(175, 0,  Wext, 0)
    op.load(180, 0,  Wext, 0)
    op.load(185, 0,  Wext, 0)
    op.load(190, 0,  Wext, 0)
    op.load(195, 0,  Wext, 0)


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


    op.recorder('Node', '-file', direc+'/FloorAcc_'+str(gm+1)+'.txt', '-timeSeries', IDTimeSeries, '-time', '-node', 4, 9, 14, 19, 24, 29, 34, 39, '-dof', 1, 'accel')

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
