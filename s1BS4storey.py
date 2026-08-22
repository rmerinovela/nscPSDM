#4-storey RC Frame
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

direc = './ResultsS4'

if(os.path.exists(direc)==False):
    os.mkdir(direc);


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
    op.node(19, 0.0,  13.2, '-mass', nmassE, nmassE, 0)    # mass - end of nodes column x = 0.0 


    op.node(20,  5.5,  0.0)    #constraint
    op.node(21,  5.5,  3.0)    #rigid
    op.node(22,  5.5,  3.3)    # spring
    op.node(23,  5.5,  3.3, '-mass', nmassI, nmassI, 0)    # mass
    op.node(24,  5.5,  3.3)    # spring
    op.node(25,  5.5,  3.6)    #rigid
    op.node(26,  5.5,  6.3)    #rigid
    op.node(27,  5.5,  6.6)    # spring
    op.node(28,  5.5,  6.6, '-mass', nmassI, nmassI, 0)    # mass
    op.node(29, 5.5,  6.6)    # spring
    op.node(30, 5.5,  6.9)    # rigid
    op.node(31, 5.5,  9.6)    # rigid
    op.node(32, 5.5,  9.9)    # spring
    op.node(33, 5.5,  9.9, '-mass', nmassI, nmassI, 0)    # mass
    op.node(34, 5.5,  9.9)    # spring
    op.node(35, 5.5,  10.2)    # rigid
    op.node(36, 5.5,  12.9)    # rigid
    op.node(37, 5.5,  13.2)    # spring
    op.node(38, 5.5,  13.2, '-mass', nmassI, nmassI, 0)    # mass - end of nodes column x = 5.5 

    op.node(39,  11.0,  0.0)    #constraint
    op.node(40,  11.0,  3.0)    #rigid
    op.node(41,  11.0,  3.3)    # spring
    op.node(42,  11.0,  3.3, '-mass', nmassI, nmassI, 0)    # mass
    op.node(43,  11.0,  3.3)    # spring
    op.node(44,  11.0,  3.6)    #rigid
    op.node(45,  11.0,  6.3)    #rigid
    op.node(46,  11.0,  6.6)    # spring
    op.node(47,  11.0,  6.6, '-mass', nmassI, nmassI, 0)    # mass
    op.node(48, 11.0,  6.6)    # spring
    op.node(49, 11.0,  6.9)    # rigid
    op.node(50, 11.0,  9.6)    # rigid
    op.node(51, 11.0,  9.9)    # spring
    op.node(52, 11.0,  9.9, '-mass', nmassI, nmassI, 0)    # mass
    op.node(53, 11.0,  9.9)    # spring
    op.node(54, 11.0,  10.2)    # rigid
    op.node(55, 11.0,  12.9)    # rigid
    op.node(56, 11.0,  13.2)    # spring
    op.node(57, 11.0,  13.2, '-mass', nmassI, nmassI, 0)    # mass - end of nodes column x = 11.0

    op.node(58,  16.5,  0.0)    #constraint
    op.node(59,  16.5,  3.0)    #rigid
    op.node(60,  16.5,  3.3)    # spring
    op.node(61,  16.5,  3.3, '-mass', nmassI, nmassI, 0)    # mass
    op.node(62,  16.5,  3.3)    # spring
    op.node(63,  16.5,  3.6)    #rigid
    op.node(64,  16.5,  6.3)    #rigid
    op.node(65,  16.5,  6.6)    # spring
    op.node(66,  16.5,  6.6, '-mass', nmassI, nmassI, 0)    # mass
    op.node(67, 16.5,  6.6)    # spring
    op.node(68, 16.5,  6.9)    # rigid
    op.node(69, 16.5,  9.6)    # rigid
    op.node(70, 16.5,  9.9)    # spring
    op.node(71, 16.5,  9.9, '-mass', nmassI, nmassI, 0)    # mass
    op.node(72, 16.5,  9.9)    # spring
    op.node(73, 16.5,  10.2)    # rigid
    op.node(74, 16.5,  12.9)    # rigid
    op.node(75, 16.5,  13.2)    # spring
    op.node(76, 16.5,  13.2, '-mass', nmassI, nmassI, 0)    # mass - end of nodes column x = 16.5

    op.node(77,  22.0,  0.0)    #constraint
    op.node(78,  22.0,  3.0)    #rigid
    op.node(79,  22.0,  3.3)    # spring
    op.node(80,  22.0,  3.3, '-mass', nmassE, nmassE, 0)    # mass
    op.node(81,  22.0,  3.3)    # spring
    op.node(82,  22.0,  3.6)    #rigid
    op.node(83,  22.0,  6.3)    #rigid
    op.node(84,  22.0,  6.6)    # spring
    op.node(85,  22.0,  6.6, '-mass', nmassE, nmassE, 0)    # mass
    op.node(86, 22.0,  6.6)    # spring
    op.node(87, 22.0,  6.9)    # rigid
    op.node(88, 22.0,  9.6)    # rigid
    op.node(89, 22.0,  9.9)    # spring
    op.node(90, 22.0,  9.9, '-mass', nmassE, nmassE, 0)    # mass
    op.node(91, 22.0,  9.9)    # spring
    op.node(92, 22.0,  10.2)    # rigid
    op.node(93, 22.0,  12.9)    # rigid
    op.node(94, 22.0,  13.2)    # spring
    op.node(95, 22.0,  13.2, '-mass', nmassE, nmassE, 0)    # mass - end of nodes column x = 22.0 

    # Beams 1st floor
    op.node(96,  0.3,  3.3)  
    op.node(97,  5.2,  3.3)
    op.node(98,  5.8,  3.3)
    op.node(99,  10.7, 3.3)
    op.node(100, 11.3, 3.3)
    op.node(101, 16.2, 3.3)
    op.node(102, 16.8, 3.3)
    op.node(103, 21.7, 3.3)

    #Beams 2nd floor
    op.node(104, 0.3,  6.6)
    op.node(105, 5.2,  6.6)
    op.node(106, 5.8,  6.6)
    op.node(107, 10.7, 6.6)
    op.node(108, 11.3, 6.6)
    op.node(109, 16.2, 6.6)
    op.node(110, 16.8, 6.6)
    op.node(111, 21.7, 6.6)

    #Beams 3rd floor
    op.node(112, 0.3,  9.9)
    op.node(113, 5.2,  9.9)
    op.node(114, 5.8,  9.9)
    op.node(115, 10.7, 9.9)
    op.node(116, 11.3, 9.9)
    op.node(117, 16.2, 9.9)
    op.node(118, 16.8, 9.9)
    op.node(119, 21.7, 9.9)

    #Beams 4th floor
    op.node(120, 0.3,  13.2)
    op.node(121, 5.2,  13.2)
    op.node(122, 5.8,  13.2)
    op.node(123, 10.7, 13.2)
    op.node(124, 11.3, 13.2)
    op.node(125, 16.2, 13.2)
    op.node(126, 16.8, 13.2)
    op.node(127, 21.7, 13.2)

    # 2nd step: Boundary Conditions

    op.fix(1,   1,	1,	1) 
    op.fix(20,  1,	1,	1) 
    op.fix(39,  1,	1,	1) 
    op.fix(58,  1,	1,	1) 
    op.fix(77,  1,	1,	1) 

    # 3rd step: Constraints
    #Rigid Diaphragm

    op.equalDOF(4, 23,	1)
    op.equalDOF(4, 42,	1)
    op.equalDOF(4, 61,	1)
    op.equalDOF(4, 80,	1)

    op.equalDOF(9, 28,	1)
    op.equalDOF(9, 47,	1)
    op.equalDOF(9, 66,	1)
    op.equalDOF(9, 85,	1)

    op.equalDOF(14, 33,	1)
    op.equalDOF(14, 52,	1)
    op.equalDOF(14, 71,	1)
    op.equalDOF(14, 90,	1)

    op.equalDOF(19, 38,	1)
    op.equalDOF(19, 57,	1)
    op.equalDOF(19, 76,	1)
    op.equalDOF(19, 95,	1)

    # 4th step: Definition Material Hysteretic Behavior

    ## colA4 & colE4
    matID1 = 1
    op.uniaxialMaterial('Pinching4', matID1, 90.01, 0.0003334, 634.35, 0.0076063, 654.6, 0.1575985, 6.34, 0.2336617, -90.01, -0.0003334, -634.35, -0.0076063, -654.6, -0.1575985, -6.34, -0.2336617, 
                         0.4, 0.999999, 0.0, 0.4, 0.999999, 0.0, 0.07, 0.05, 0.0, 0.0, 0.99, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 10.0, 'energy')
                         
    ## colB4, colC4, colD4
    matID2 = 2
    op.uniaxialMaterial('Pinching4', matID2, 90.03, 0.0003334, 665.38, 0.0078288, 685.28, 0.1552534, 6.65, 0.2335417, -90.03, -0.0003334, -665.38, -0.0078288, -685.28, -0.1552534, -6.65, -0.2335417, 
                         0.4, 0.999999, 0.0, 0.4, 0.999999, 0.0, 0.07, 0.05, 0.0, 0.0, 0.99, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 10.0, 'energy')
                         
    ## colA3 & colE3
    matID3 = 3
    op.uniaxialMaterial('Pinching4', matID3, 90.03, 0.0003334, 665.38, 0.0078288, 685.28, 0.1552534, 6.65, 0.2335417, -90.03, -0.0003334, -665.38, -0.0078288, -685.28, -0.1552534, -6.65, -0.2335417, 
                         0.4, 0.999999, 0.0, 0.4, 0.999999, 0.0, 0.07, 0.05, 0.0, 0.0, 0.99, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 10.0, 'energy')
                         
    ## colB3, colC3, colD3
    matID4 = 4
    op.uniaxialMaterial('Pinching4', matID4, 90.03, 0.0003335, 723.75, 0.0079514, 743.02, 0.1507033, 7.24, 0.2302176, -90.03, -0.0003335, -723.75, -0.0079514, -743.02, -0.1507033, -7.24, -0.2302176, 
                         0.4, 0.999999, 0.0, 0.4, 0.999999, 0.0, 0.07, 0.05, 0.0, 0.0, 0.99, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 10.0, 'energy')

    ## colA2 & colE2
    matID5 = 5
    op.uniaxialMaterial('Pinching4', matID5, 89.97, 0.0003332, 694.22, 0.0077363, 712.7, 0.1445898, 6.94, 0.2219531, -89.97, -0.0003332, -694.22, -0.0077363, -712.7, -0.1445898, -6.94, -0.2219531, 
                        0.4, 0.999999, 0.0, 0.4, 0.999999, 0.0, 0.07, 0.05, 0.0, 0.0, 0.99, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 10.0, 'energy')
                        
    ## colB2, colC2, colD2
    matID6 = 6
    op.uniaxialMaterial('Pinching4', matID6, 89.98, 0.0003333, 778.4, 0.0081448, 797.0, 0.1459382, 7.78, 0.2273865, -89.98, -0.0003333, -778.4, -0.0081448, -797.0, -0.1459382, -7.78, -0.2273865, 
                        0.4, 0.999999, 0.0, 0.4, 0.999999, 0.0, 0.07, 0.05, 0.0, 0.0, 0.99, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 10.0, 'energy')

    ## colA1 & colE1
    matID7 = 7
    op.uniaxialMaterial('Pinching4', matID7, 90.03, 0.0003335, 723.75, 0.0079514, 743.6, 0.1549685, 7.24, 0.2344827, -90.03, -0.0003335, -723.75, -0.0079514, -743.6, -0.1549685, -7.24, -0.2344827, 
                        0.4, 0.999999, 0.0, 0.4, 0.999999, 0.0, 0.07, 0.05, 0.0, 0.0, 0.99, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 10.0, 'energy')
                        
    ## colB1, colC1, colD1
    matID8 = 8
    op.uniaxialMaterial('Pinching4', matID8, 89.96, 0.0003332, 831.43, 0.0084245, 849.9, 0.1452674, 8.31, 0.2295122, -89.96, -0.0003332, -831.43, -0.0084245, -849.9, -0.1452674, -8.31, -0.2295122, 
                        0.4, 0.999999, 0.0, 0.4, 0.999999, 0.0, 0.07, 0.05, 0.0, 0.0, 0.99, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 10.0, 'energy')
                        
                        
    ## beams, stories 1, 2, 3 & 4
    matID9 = 9
    op.uniaxialMaterial('Pinching4', matID9, 45.0, 0.0003333, 145.02, 0.0042266, 155.05, 0.1528266, 1.45, 0.3961889, -45.0, -0.0003333, -188.52, -0.0045188, -199.24, -0.1633923, -1.89, -0.4235794, 
                        0.4, 0.999999, 0.0, 0.4, 0.999999, 0.0, 0.07, 0.05, 0.0, 0.0, 0.99, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 10.0, 'energy')
                        
                        
    ## jointA4 & jointE4
    matID10 = 10
    op.uniaxialMaterial('HystereticSM', matID10, 623.33, 0.0002, 760.42, 0.0050019, 760.58, 0.0100038, 7.6, 0.0400153, -623.33, -0.0002, -760.42, -0.0050019, -760.58, -0.0100038, -7.6, -0.0400153, 
                        0.5, 0.20493, 0.0, 0.0, 0.5)
                        
    ## jointB4, jointC4, jointD4
    matID11 = 11
    op.uniaxialMaterial('HystereticSM', matID11, 679.76, 0.0003, 1354.27, 0.0075008, 1354.44, 0.0150015, 13.54, 0.0399791, -679.76, -0.0003, -1354.27, -0.0075008, -1354.44, -0.0150015, -13.54, -0.0399791, 
                        0.5, 0.12549, 0.0, 0.0, 0.5)

    ## jointA3 & jointE3
    matID12 = 12
    op.uniaxialMaterial('HystereticSM', matID12, 268.5, 0.0002, 321.96, 0.0049976, 322.03, 0.0099952, 3.22, 0.0399809, -268.5, -0.0002, -321.96, -0.0049976, -322.03, -0.0099952, -3.22, -0.0399809, 
                        0.5, 0.20849, 0.0, 0.0, 0.5)
                        
    ## jointB3, jointC3, jointD3
    matID13 = 13
    op.uniaxialMaterial('HystereticSM', matID13, 308.28, 0.0003, 573.38, 0.0075002, 573.46, 0.0150004, 5.73, 0.039976, -308.28, -0.0003, -573.38, -0.0075002, -573.46, -0.0150004, -5.73, -0.039976, 
                        0.5, 0.13441, 0.0, 0.0, 0.5)
                        
    ## jointA2 & jointE2
    matID14 = 14
    op.uniaxialMaterial('HystereticSM', matID14, 289.07, 0.0002, 342.19, 0.0049977, 342.26, 0.0099955, 3.42, 0.0399818, -289.07, -0.0002, -342.19, -0.0049977, -342.26, -0.0099955, -3.42, -0.0399818, 
                        0.5, 0.21119, 0.0, 0.0, 0.5)

                      
    ## jointB2, jointC2, jointD2
    matID15 = 15
    op.uniaxialMaterial('HystereticSM', matID15, 343.49, 0.0003, 609.43, 0.0075001, 609.52, 0.0150003, 6.09, 0.0399758, -343.49, -0.0003, -609.43, -0.0075001, -609.52, -0.0150003, -6.09, -0.0399758, 
                        0.5, 0.1409, 0.0, 0.0, 0.5)
      
                        
    ## jointA1 & jointE1
    matID16 = 16
    op.uniaxialMaterial('HystereticSM', matID16, 308.28, 0.0002, 361.3, 0.0049975, 361.38, 0.009995, 3.61, 0.0399799, -308.28, -0.0002, -361.3, -0.0049975, -361.38, -0.009995, -3.61, -0.0399799, 
                        0.5, 0.21331, 0.0, 0.0, 0.5)

    ## jointB1, jointC1, jointD1
    matID17 = 17
    op.uniaxialMaterial('HystereticSM', matID17, 375.4, 0.0003, 643.45, 0.0075005, 643.54, 0.015001, 6.43, 0.0399778, -375.4, -0.0003, -643.45, -0.0075005, -643.54, -0.015001, -6.43, -0.0399778, 
                        0.5, 0.14585, 0.0, 0.0, 0.5)
                        
                        
                        
    matIDR = 100
    op.uniaxialMaterial('Elastic', matIDR, 1e12) 


    #5th step: Definition of Element Sections
    # Plastic Hinge Sections 
    ## colA4 & colE4                   
    secID1 = 1
    op.section('Uniaxial', secID1, matID1, 'Mz')

    ## colB4, colC4, colD4                  
    secID2 = 2
    op.section('Uniaxial', secID2, matID2, 'Mz')

    ## colA3 & colE3                   
    secID3 = 3
    op.section('Uniaxial', secID3, matID3, 'Mz')

    ## colB3, colC3, colD3                  
    secID4 = 4
    op.section('Uniaxial', secID4, matID4, 'Mz')  
                     
    ## colA2 & colE2                   
    secID5 = 5
    op.section('Uniaxial', secID5, matID5, 'Mz')

    ## colB2, colC2, colD2                  
    secID6 = 6
    op.section('Uniaxial', secID6, matID6, 'Mz')

    ## colA1 & colE1                   
    secID7 = 7
    op.section('Uniaxial', secID7, matID7, 'Mz')

    ## colB1, colC1, colD1                  
    secID8 = 8
    op.section('Uniaxial', secID8, matID8, 'Mz')

    ## beams, stories 1, 2, 3 & 4                   
    secID9 = 9
    op.section('Uniaxial', secID9, matID9, 'Mz')

    #Elastic Sections
    # Columns
    secID10 = 10 
    op.section('Elastic', secID10, 25000000.0, 0.36, 0.0108)
    #Beams
    secID11 = 11
    op.section('Elastic', secID11, 25000000.0, 0.18, 0.0054)

    # 6th step: Geometric transformation
    geotraf1 = 1
    op.geomTransf('Linear', geotraf1)

    #7th step Definition of Elements
    #Beams
    intTag1 = 1
    op.beamIntegration('HingeRadau', intTag1, secID9, 0.2526, secID9, 0.2526, secID11)
    #op.beamIntegration('Trapezoidal', intTag1, 200, 6)

    #Columns A1 & E1
    intTag2 = 2
    op.beamIntegration('HingeRadau', intTag2, secID7, 0.495, secID7, 0.495, secID10)

    #Columns A2 & E2
    intTag3 = 3
    op.beamIntegration('HingeRadau', intTag3, secID5, 0.495, secID5, 0.495, secID10)

    #Columns A3 & E3
    intTag4 = 4
    op.beamIntegration('HingeRadau', intTag4, secID3, 0.495, secID3, 0.495, secID10)

    #Columns A4 & E4
    intTag5 = 5
    op.beamIntegration('HingeRadau', intTag5, secID1, 0.495, secID1, 0.495, secID10)

    #Columns B1, C1, D1 
    intTag6 = 6
    op.beamIntegration('HingeRadau', intTag6, secID8, 0.495, secID8, 0.495, secID10)

    #Columns B2, C2, D2 
    intTag7 = 7
    op.beamIntegration('HingeRadau', intTag7, secID6, 0.495, secID6, 0.495, secID10)

    #Columns B3, C3, D3 
    intTag8 = 8
    op.beamIntegration('HingeRadau', intTag8, secID4, 0.495, secID4, 0.495, secID10)

    #Columns B4, C4, D4 
    intTag9 = 9
    op.beamIntegration('HingeRadau', intTag9, secID2, 0.495, secID2, 0.495, secID10)


    #Columns
    Ar = 0.36*1000
    Ir = 0.0108*1000
    op.element('forceBeamColumn', 1, 1, 2, geotraf1, intTag2, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 2, 2, 3 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('zeroLength', 3, 3, 4, '-mat', matIDR, matIDR, matID16, '-dir', 1, 2, 3) #Joint
    op.element('zeroLength', 4, 4, 5, '-mat', matIDR, matIDR, matID16, '-dir', 1, 2, 3) #Joint
    op.element('elasticBeamColumn', 5, 5, 6 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('forceBeamColumn', 6, 6, 7, geotraf1, intTag3, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 7, 7, 8 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('zeroLength', 8, 8, 9, '-mat', matIDR, matIDR, matID14, '-dir', 1, 2, 3) #Joint
    op.element('zeroLength', 9, 9, 10, '-mat', matIDR, matIDR, matID14, '-dir', 1, 2, 3) #Joint
    op.element('elasticBeamColumn', 10, 10, 11 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('forceBeamColumn', 11, 11, 12, geotraf1, intTag4, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 12, 12, 13 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('zeroLength', 13, 13, 14, '-mat', matIDR, matIDR, matID12, '-dir', 1, 2, 3) #Joint
    op.element('zeroLength', 14, 14, 15, '-mat', matIDR, matIDR, matID12, '-dir', 1, 2, 3) #Joint
    op.element('elasticBeamColumn', 15, 15, 16 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('forceBeamColumn', 16, 16, 17, geotraf1, intTag5, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 17, 17, 18 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('zeroLength', 18, 18, 19, '-mat', matIDR, matIDR, matID10, '-dir', 1, 2, 3) #Joint

    op.element('forceBeamColumn', 19, 20, 21, geotraf1, intTag6, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 20, 21, 22 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('zeroLength', 21, 22, 23, '-mat', matIDR, matIDR, matID17, '-dir', 1, 2, 3) #Joint
    op.element('zeroLength', 22, 23, 24, '-mat', matIDR, matIDR, matID17, '-dir', 1, 2, 3) #Joint
    op.element('elasticBeamColumn', 23, 24, 25 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('forceBeamColumn', 24, 25, 26, geotraf1, intTag7, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 25, 26, 27 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('zeroLength', 26, 27, 28, '-mat', matIDR, matIDR, matID15, '-dir', 1, 2, 3) #Joint
    op.element('zeroLength', 27, 28, 29, '-mat', matIDR, matIDR, matID15, '-dir', 1, 2, 3) #Joint
    op.element('elasticBeamColumn', 28, 29, 30 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('forceBeamColumn', 29, 30, 31, geotraf1, intTag8, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 30, 31, 32 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('zeroLength', 31, 32, 33, '-mat', matIDR, matIDR, matID13, '-dir', 1, 2, 3) #Joint
    op.element('zeroLength', 32, 33, 34, '-mat', matIDR, matIDR, matID13, '-dir', 1, 2, 3) #Joint
    op.element('elasticBeamColumn', 33, 34, 35 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('forceBeamColumn', 34, 35, 36, geotraf1, intTag9, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 35, 36, 37 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('zeroLength', 36, 37, 38, '-mat', matIDR, matIDR, matID11, '-dir', 1, 2, 3) #Joint

    op.element('forceBeamColumn', 37, 39, 40, geotraf1, intTag6, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 38, 40, 41, Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('zeroLength', 39, 41, 42, '-mat', matIDR, matIDR, matID17, '-dir', 1, 2, 3) #Joint
    op.element('zeroLength', 40, 42, 43, '-mat', matIDR, matIDR, matID17, '-dir', 1, 2, 3) #Joint
    op.element('elasticBeamColumn', 41, 43, 44 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('forceBeamColumn', 42, 44, 45, geotraf1, intTag7, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 43, 45, 46 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('zeroLength', 44, 46, 47, '-mat', matIDR, matIDR, matID15, '-dir', 1, 2, 3) #Joint
    op.element('zeroLength', 45, 47, 48, '-mat', matIDR, matIDR, matID15, '-dir', 1, 2, 3) #Joint
    op.element('elasticBeamColumn', 46, 48, 49 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('forceBeamColumn', 47, 49, 50, geotraf1, intTag8, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 48, 50, 51 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('zeroLength', 49, 51, 52, '-mat', matIDR, matIDR, matID13, '-dir', 1, 2, 3) #Joint
    op.element('zeroLength', 50, 52, 53, '-mat', matIDR, matIDR, matID13, '-dir', 1, 2, 3) #Joint
    op.element('elasticBeamColumn', 51, 53, 54 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('forceBeamColumn', 52, 54, 55, geotraf1, intTag9, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 53, 55, 56 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('zeroLength', 54, 56, 57, '-mat', matIDR, matIDR, matID11, '-dir', 1, 2, 3) #Joint

    op.element('forceBeamColumn', 55, 58, 59, geotraf1, intTag6, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 56, 59, 60, Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('zeroLength', 57, 60, 61, '-mat', matIDR, matIDR, matID17, '-dir', 1, 2, 3) #Joint
    op.element('zeroLength', 58, 61, 62, '-mat', matIDR, matIDR, matID17, '-dir', 1, 2, 3) #Joint
    op.element('elasticBeamColumn', 59, 62, 63 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('forceBeamColumn', 60, 63, 64, geotraf1, intTag7, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 61, 64, 65 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('zeroLength', 62, 65, 66, '-mat', matIDR, matIDR, matID15, '-dir', 1, 2, 3) #Joint
    op.element('zeroLength', 63, 66, 67, '-mat', matIDR, matIDR, matID15, '-dir', 1, 2, 3) #Joint
    op.element('elasticBeamColumn', 64, 67, 68 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('forceBeamColumn', 65, 68, 69, geotraf1, intTag8, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 66, 69, 70 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('zeroLength', 67, 70, 71, '-mat', matIDR, matIDR, matID13, '-dir', 1, 2, 3) #Joint
    op.element('zeroLength', 68, 71, 72, '-mat', matIDR, matIDR, matID13, '-dir', 1, 2, 3) #Joint
    op.element('elasticBeamColumn', 69, 72, 73 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('forceBeamColumn', 70, 73, 74, geotraf1, intTag9, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 71, 74, 75 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('zeroLength', 72, 75, 76, '-mat', matIDR, matIDR, matID11, '-dir', 1, 2, 3) #Joint

    op.element('forceBeamColumn', 73, 77, 78, geotraf1, intTag2, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 74, 78, 79 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('zeroLength', 75, 79, 80, '-mat', matIDR, matIDR, matID16, '-dir', 1, 2, 3) #Joint
    op.element('zeroLength', 76, 80, 81, '-mat', matIDR, matIDR, matID16, '-dir', 1, 2, 3) #Joint
    op.element('elasticBeamColumn', 77, 81, 82 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('forceBeamColumn', 78, 82, 83, geotraf1, intTag3, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 79, 83, 84 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('zeroLength', 80, 84, 85, '-mat', matIDR, matIDR, matID14, '-dir', 1, 2, 3) #Joint
    op.element('zeroLength', 81, 85, 86, '-mat', matIDR, matIDR, matID14, '-dir', 1, 2, 3) #Joint
    op.element('elasticBeamColumn', 82, 86, 87 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('forceBeamColumn', 83, 87, 88, geotraf1, intTag4, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 84, 88, 89 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('zeroLength', 85, 89, 90, '-mat', matIDR, matIDR, matID12, '-dir', 1, 2, 3) #Joint
    op.element('zeroLength', 86, 90, 91, '-mat', matIDR, matIDR, matID12, '-dir', 1, 2, 3) #Joint
    op.element('elasticBeamColumn', 87, 91, 92 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('forceBeamColumn', 88, 92, 93, geotraf1, intTag5, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 89, 93, 94 , Ar, 25000000.0, Ir, geotraf1)   #rigid
    op.element('zeroLength', 90, 94, 95, '-mat', matIDR, matIDR, matID10, '-dir', 1, 2, 3) #Joint


    #Beams
    #1st story

    op.element('elasticBeamColumn', 91, 4, 96 , Ar, 25000000.0, Ir, geotraf1)
    op.element('forceBeamColumn', 92, 96, 97, geotraf1, intTag1, '-iter', 1000, 1e-12) #Beam
    op.element('elasticBeamColumn', 93, 97, 23 , Ar, 25000000.0, Ir, geotraf1)
    op.element('elasticBeamColumn', 94, 23, 98 , Ar, 25000000.0, Ir, geotraf1)
    op.element('forceBeamColumn', 95, 98, 99, geotraf1, intTag1, '-iter', 1000, 1e-12) #Beam
    op.element('elasticBeamColumn', 96, 99, 42 , Ar, 25000000.0, Ir, geotraf1)
    op.element('elasticBeamColumn', 97, 42, 100 , Ar, 25000000.0, Ir, geotraf1)
    op.element('forceBeamColumn', 98, 100, 101, geotraf1, intTag1, '-iter', 1000, 1e-12) #Beam
    op.element('elasticBeamColumn', 99, 101, 61 , Ar, 25000000.0, Ir, geotraf1)
    op.element('elasticBeamColumn', 100, 61, 102 , Ar, 25000000.0, Ir, geotraf1)
    op.element('forceBeamColumn', 101, 102, 103, geotraf1, intTag1, '-iter', 1000, 1e-12) #Beam
    op.element('elasticBeamColumn', 102, 103, 80 , Ar, 25000000.0, Ir, geotraf1)

    #2nd story

    op.element('elasticBeamColumn', 103, 9, 104 , Ar, 25000000.0, Ir, geotraf1)
    op.element('forceBeamColumn', 104, 104, 105, geotraf1, intTag1, '-iter', 1000, 1e-12) #Beam
    op.element('elasticBeamColumn', 105, 105, 28 , Ar, 25000000.0, Ir, geotraf1)
    op.element('elasticBeamColumn', 106, 28, 106 , Ar, 25000000.0, Ir, geotraf1)
    op.element('forceBeamColumn', 107, 106, 107, geotraf1, intTag1, '-iter', 1000, 1e-12) #Beam
    op.element('elasticBeamColumn', 108, 107, 47 , Ar, 25000000.0, Ir, geotraf1)
    op.element('elasticBeamColumn', 109, 47, 108 , Ar, 25000000.0, Ir, geotraf1)
    op.element('forceBeamColumn', 110, 108, 109, geotraf1, intTag1, '-iter', 1000, 1e-12) #Beam
    op.element('elasticBeamColumn', 111, 109, 66 , Ar, 25000000.0, Ir, geotraf1)
    op.element('elasticBeamColumn', 112, 66, 110 , Ar, 25000000.0, Ir, geotraf1)
    op.element('forceBeamColumn', 113, 110, 111, geotraf1, intTag1, '-iter', 1000, 1e-12) #Beam
    op.element('elasticBeamColumn', 114, 111, 85 , Ar, 25000000.0, Ir, geotraf1)

    #3rd story

    op.element('elasticBeamColumn', 115, 14, 112 , Ar, 25000000.0, Ir, geotraf1)
    op.element('forceBeamColumn', 116, 112, 113, geotraf1, intTag1, '-iter', 1000, 1e-12) #Beam
    op.element('elasticBeamColumn', 117, 113, 33 , Ar, 25000000.0, Ir, geotraf1)
    op.element('elasticBeamColumn', 118, 33, 114 , Ar, 25000000.0, Ir, geotraf1)
    op.element('forceBeamColumn', 119, 114, 115, geotraf1, intTag1, '-iter', 1000, 1e-12) #Beam
    op.element('elasticBeamColumn', 120, 115, 52 , Ar, 25000000.0, Ir, geotraf1)
    op.element('elasticBeamColumn', 121, 52, 116 , Ar, 25000000.0, Ir, geotraf1)
    op.element('forceBeamColumn', 122, 116, 117, geotraf1, intTag1, '-iter', 1000, 1e-12) #Beam
    op.element('elasticBeamColumn', 123, 117, 71 , Ar, 25000000.0, Ir, geotraf1)
    op.element('elasticBeamColumn', 124, 71, 118 , Ar, 25000000.0, Ir, geotraf1)
    op.element('forceBeamColumn', 125, 118, 119, geotraf1, intTag1, '-iter', 1000, 1e-12) #Beam
    op.element('elasticBeamColumn', 126, 119, 90 , Ar, 25000000.0, Ir, geotraf1)

    #4th story

    op.element('elasticBeamColumn', 127, 19, 120 , Ar, 25000000.0, Ir, geotraf1)
    op.element('forceBeamColumn', 128, 120, 121, geotraf1, intTag1, '-iter', 1000, 1e-12) #Beam
    op.element('elasticBeamColumn', 129, 121, 38 , Ar, 25000000.0, Ir, geotraf1)
    op.element('elasticBeamColumn', 130, 38, 122 , Ar, 25000000.0, Ir, geotraf1)
    op.element('forceBeamColumn', 131, 122, 123, geotraf1, intTag1, '-iter', 1000, 1e-12) #Beam
    op.element('elasticBeamColumn', 132, 123, 57 , Ar, 25000000.0, Ir, geotraf1)
    op.element('elasticBeamColumn', 133, 57, 124 , Ar, 25000000.0, Ir, geotraf1)
    op.element('forceBeamColumn', 134, 124, 125, geotraf1, intTag1, '-iter', 1000, 1e-12) #Beam
    op.element('elasticBeamColumn', 135, 125, 76 , Ar, 25000000.0, Ir, geotraf1)
    op.element('elasticBeamColumn', 136, 76, 126 , Ar, 25000000.0, Ir, geotraf1)
    op.element('forceBeamColumn', 137, 126, 127, geotraf1, intTag1, '-iter', 1000, 1e-12) #Beam
    op.element('elasticBeamColumn', 138, 127, 95 , Ar, 25000000.0, Ir, geotraf1)

    op.element('zeroLength', 139, 3, 5,   '-mat', matIDR, matIDR, '-dir', 2, 3)
    op.element('zeroLength', 140, 8, 10, '-mat', matIDR, matIDR, '-dir', 2, 3)
    op.element('zeroLength', 141, 13, 15, '-mat', matIDR, matIDR, '-dir', 2, 3)

    op.element('zeroLength', 142, 22, 24, '-mat', matIDR, matIDR, '-dir', 2, 3)
    op.element('zeroLength', 143, 27, 29, '-mat', matIDR, matIDR, '-dir', 2, 3)
    op.element('zeroLength', 144, 32, 34, '-mat', matIDR, matIDR, '-dir', 2, 3)

    op.element('zeroLength', 145, 41, 43, '-mat', matIDR, matIDR, '-dir', 2, 3)
    op.element('zeroLength', 146, 46, 48, '-mat', matIDR, matIDR, '-dir', 2, 3)
    op.element('zeroLength', 147, 51, 53, '-mat', matIDR, matIDR, '-dir', 2, 3)

    op.element('zeroLength', 148, 60, 62, '-mat', matIDR, matIDR, '-dir', 2, 3)
    op.element('zeroLength', 149, 65, 67, '-mat', matIDR, matIDR, '-dir', 2, 3)
    op.element('zeroLength', 150, 70, 72, '-mat', matIDR, matIDR, '-dir', 2, 3)

    op.element('zeroLength', 151, 79, 81, '-mat', matIDR, matIDR, '-dir', 2, 3)
    op.element('zeroLength', 152, 84, 86, '-mat', matIDR, matIDR, '-dir', 2, 3)
    op.element('zeroLength', 153, 89, 91, '-mat', matIDR, matIDR, '-dir', 2, 3)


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

    op.load(23, 0,  Wint, 0)
    op.load(28, 0, Wint, 0)
    op.load(33, 0,  Wint, 0)
    op.load(38, 0, Wint, 0)

    op.load(42, 0,  Wint, 0)
    op.load(47, 0, Wint, 0)
    op.load(52, 0,  Wint, 0)
    op.load(57, 0, Wint, 0)

    op.load(61, 0,  Wint, 0)
    op.load(66, 0, Wint, 0)
    op.load(71, 0,  Wint, 0)
    op.load(76, 0, Wint, 0)

    op.load(80, 0,  Wext, 0)
    op.load(85, 0,  Wext, 0)
    op.load(90, 0,  Wext, 0)
    op.load(95, 0,  Wext, 0)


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


    op.recorder('Node', '-file', direc+'/FloorAcc_'+str(gm+1)+'.txt', '-timeSeries', IDTimeSeries, '-time', '-node', 4, 9, 14, 19, '-dof', 1, 'accel')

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
