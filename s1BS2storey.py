#2-storey RC Frame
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

direc = './ResultsS2'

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
    op.node(9,  0.0,  6.6, '-mass', nmassE, nmassE, 0)    # mass - end of nodes column x = 0.0 

    op.node(10,  5.5,  0.0)    #constraint
    op.node(11,  5.5,  3.0)    #rigid
    op.node(12,  5.5,  3.3)    # spring
    op.node(13,  5.5,  3.3, '-mass', nmassI, nmassI, 0)    # mass
    op.node(14,  5.5,  3.3)    # spring
    op.node(15,  5.5,  3.6)    #rigid
    op.node(16,  5.5,  6.3)    #rigid
    op.node(17,  5.5,  6.6)    # spring
    op.node(18,  5.5,  6.6, '-mass', nmassI, nmassI, 0)    # mass - end of nodes column x = 5.5 

    op.node(19,  11.0,  0.0)    #constraint
    op.node(20,  11.0,  3.0)    #rigid
    op.node(21,  11.0,  3.3)    # spring
    op.node(22,  11.0,  3.3, '-mass', nmassI, nmassI, 0)    # mass
    op.node(23,  11.0,  3.3)    # spring
    op.node(24,  11.0,  3.6)    #rigid
    op.node(25,  11.0,  6.3)    #rigid
    op.node(26,  11.0,  6.6)    # spring
    op.node(27,  11.0,  6.6, '-mass', nmassI, nmassI, 0)    # mass - end of nodes column x = 11.0 

    op.node(28,  16.5,  0.0)    #constraint
    op.node(29,  16.5,  3.0)    #rigid
    op.node(30,  16.5,  3.3)    # spring
    op.node(31,  16.5,  3.3, '-mass', nmassI, nmassI, 0)    # mass
    op.node(32,  16.5,  3.3)    # spring
    op.node(33,  16.5,  3.6)    #rigid
    op.node(34,  16.5,  6.3)    #rigid
    op.node(35,  16.5,  6.6)    # spring
    op.node(36,  16.5,  6.6, '-mass', nmassI, nmassI, 0)    # mass - end of nodes column x = 16.5 

    op.node(37,  22.0,  0.0)    #constraint
    op.node(38,  22.0,  3.0)    #rigid
    op.node(39,  22.0,  3.3)    # spring
    op.node(40,  22.0,  3.3, '-mass', nmassE, nmassE, 0)    # mass
    op.node(41,  22.0,  3.3)    # spring
    op.node(42,  22.0,  3.6)    #rigid
    op.node(43,  22.0,  6.3)    #rigid
    op.node(44,  22.0,  6.6)    # spring
    op.node(45,  22.0,  6.6, '-mass', nmassE, nmassE, 0)    # mass - end of nodes column x = 22.0 

    # Beams 1st floor
    op.node(46, 0.3,  3.3)  
    op.node(47, 5.2,  3.3)
    op.node(48, 5.8,  3.3)
    op.node(49, 10.7, 3.3)
    op.node(50, 11.3, 3.3)
    op.node(51, 16.2, 3.3)
    op.node(52, 16.8, 3.3)
    op.node(53, 21.7, 3.3)

    #Beams 2nd floor
    op.node(54, 0.3,  6.6)
    op.node(55, 5.2,  6.6)
    op.node(56, 5.8,  6.6)
    op.node(57, 10.7, 6.6)
    op.node(58, 11.3, 6.6)
    op.node(59, 16.2, 6.6)
    op.node(60, 16.8, 6.6)
    op.node(61, 21.7, 6.6)


    # 2nd step: Boundary Conditions

    op.fix(1,   1,	1,	1) 
    op.fix(10,   1,	1,	1) 
    op.fix(19,  1,	1,	1) 
    op.fix(28,  1,	1,	1) 
    op.fix(37,  1,	1,	1) 

    # 3rd step: Constraints
    #Rigid Diaphragm

    op.equalDOF(4, 13,	1)
    op.equalDOF(4, 22,	1)
    op.equalDOF(4, 31,	1)
    op.equalDOF(4, 40,	1)

    op.equalDOF(9, 18,	1)
    op.equalDOF(9, 27,	1)
    op.equalDOF(9, 36,	1)
    op.equalDOF(9, 45,	1)


    # 4th step: Definition Material Hysteretic Behavior

    ## colA2 & colE2
    matID1 = 1
    op.uniaxialMaterial('Pinching4', matID1, 90.01, 0.0003334, 168.55, 0.0047814, 186.69, 0.1391696, 1.69, 0.4239564, -90.01, -0.0003334, -168.55, -0.0047814, -186.69, -0.1391696, -1.69, -0.4239564, 
                        0.4, 0.999999, 0.0, 0.4, 0.999999, 0.0, 0.07, 0.05, 0.0, 0.0, 0.99, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 10.0, 'energy')
    ## colB2, colC2, colD2
    matID2 = 2
    op.uniaxialMaterial('Pinching4', matID2, 90.0, 0.0003333, 540.55, 0.0076075, 559.66, 0.149182, 5.41, 0.2252572, -90.0, -0.0003333, -540.55, -0.0076075, -559.66, -0.149182, -5.41, -0.2252572, 
                        0.4, 0.999999, 0.0, 0.4, 0.999999, 0.0, 0.07, 0.05, 0.0, 0.0, 0.99, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 10.0, 'energy')
    ## colA1 & colE1
    matID3 = 3
    op.uniaxialMaterial('Pinching4', matID3, 90.01, 0.0003334, 205.45, 0.0047007, 225.84, 0.1557108, 2.05, 0.4250117, -90.01, -0.0003334, -205.45, -0.0047007, -225.84, -0.1557108, -2.05, -0.4250117, 
                        0.4, 0.999999, 0.0, 0.4, 0.999999, 0.0, 0.07, 0.05, 0.0, 0.0, 0.99, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 10.0, 'energy')             
    ## colB1, colC1, colD1
    matID4 = 4
    op.uniaxialMaterial('Pinching4', matID4, 89.98, 0.0003333, 605.14, 0.0078658, 623.23, 0.1419011, 6.05, 0.2205589, -89.98, -0.0003333, -605.14, -0.0078658, -623.23, -0.1419011, -6.05, -0.2205589, 
                        0.4, 0.999999, 0.0, 0.4, 0.999999, 0.0, 0.07, 0.05, 0.0, 0.0, 0.99, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 10.0, 'energy')
                        
    ## beams, stories 1 & 2
    matID5 = 5
    op.uniaxialMaterial('Pinching4', matID5, 45.0, 0.0003333, 111.97, 0.0042798, 121.31, 0.1426894, 1.12, 0.3963297, -44.99, -0.0003333, -145.56, -0.0047781, -155.99, -0.1593016, -1.46, -0.4424713, 
                        0.4, 0.999999, 0.0, 0.4, 0.999999, 0.0, 0.07, 0.05, 0.0, 0.0, 0.99, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 10.0, 'energy')
                        
    ## jointA2 & jointE2
    matID6 = 6
    op.uniaxialMaterial('HystereticSM', matID6, 512.68, 0.0002, 646.97, 0.0050016, 647.1, 0.0100031, 6.47, 0.0400125, -512.68, -0.0002, -646.97, -0.0050016, -647.1, -0.0100031, -6.47, -0.0400125, 
                        0.5, 0.19811, 0.0, 0.0, 0.5)
                        
    ## jointB2, jointC2, jointD2
    matID7 = 7
    op.uniaxialMaterial('HystereticSM', matID7, 591.55, 0.0003, 1262.73, 0.0075008, 1262.88, 0.0150016, 12.63, 0.0399792, -591.55, -0.0003, -1262.73, -0.0075008, -1262.88, -0.0150016, -12.63, -0.0399792, 
                        0.5, 0.11712, 0.0, 0.0, 0.5)
                         
    ## jointA1 & jointE1
    matID8 = 8
    op.uniaxialMaterial('HystereticSM', matID8, 245.81, 0.0002, 298.89, 0.0049986, 298.95, 0.0099971, 2.99, 0.0399886, -245.81, -0.0002, -298.89, -0.0049986, -298.95, -0.0099971, -2.99, -0.0399886, 
                        0.5, 0.2056, 0.0, 0.0, 0.5)
                         
    ## jointB1, jointC1, jointD1
    matID9 = 9
    op.uniaxialMaterial('HystereticSM', matID9, 268.26, 0.0003, 534.61, 0.0074998, 534.68, 0.0149996, 5.35, 0.0399739, -268.26, -0.0003, -534.61, -0.0074998, -534.68, -0.0149996, -5.35, -0.0399739, 
                        0.5, 0.12545, 0.0, 0.0, 0.5)
     
    matIDR = 100
    op.uniaxialMaterial('Elastic', matIDR, 1e12) 
                        
    #5th step: Definition of Element Sections
    # Plastic Hinge Sections                    
    ## colA2 & colE2                   
    secID1 = 1
    op.section('Uniaxial', secID1, matID1, 'Mz')

    ## colB2, colC2, colD2                  
    secID2 = 2
    op.section('Uniaxial', secID2, matID2, 'Mz')

    ## colA1 & colE1                   
    secID3 = 3
    op.section('Uniaxial', secID3, matID3, 'Mz')

    ## colB1, colC1, colD1                  
    secID4 = 4
    op.section('Uniaxial', secID4, matID4, 'Mz')

    ## beams, stories 1 & 2                   
    secID5 = 5
    op.section('Uniaxial', secID5, matID5, 'Mz')

    #Elastic Sections
    # Columns
    secID6 = 6 
    op.section('Elastic', secID6, 25000000.0, 0.36, 0.0108)
    #Beams
    secID7 = 7
    op.section('Elastic', secID7, 25000000.0, 0.18, 0.0054)

    op.uniaxialMaterial("Elastic", 1000, 25000000.0*0.18)

    op.section("Aggregator", 200,
                1000, "P",
                secID5, "Mz")



    # 6th step: Geometric transformation
    # Base Columns
    geotraf1 = 1
    op.geomTransf('Linear', geotraf1)
    #, '-jntOffset', 0, 0, 0, -0.3)

    #Columns
    geotraf2 = 2
    op.geomTransf('Linear', geotraf2)
    #, '-jntOffset', 0, 0.3, 0, -0.3)

    #Beams
    geotraf3 = 3
    op.geomTransf('Linear', geotraf3)
    #, '-jntOffset', 0, 0.3, 0, -0.3)


    #7th step Definition of Elements
    #Beams
    intTag1 = 1
    op.beamIntegration('HingeRadau', intTag1, secID5, 0.2526, secID5, 0.2526, secID7)
    #op.beamIntegration('Trapezoidal', intTag1, 200, 6)

    #Columns A1 & E1
    intTag2 = 2
    op.beamIntegration('HingeRadau', intTag2, secID3, 0.2376, secID3, 0.2376, secID6)

    #Columns A2 & E2
    intTag3 = 3
    op.beamIntegration('HingeRadau', intTag3, secID1, 0.2376, secID1, 0.2376, secID6)

    #Columns B1, C1, D1 
    intTag4 = 4
    op.beamIntegration('HingeRadau', intTag4, secID4, 0.495, secID4, 0.495, secID6)

    #Columns B2, C2, D2 
    intTag5 = 5
    op.beamIntegration('HingeRadau', intTag5, secID2, 0.495, secID2, 0.495, secID6)


    #Columns
    Ar = 0.36*1000
    Ir = 0.0108*1000
    op.element('forceBeamColumn', 1, 1, 2, geotraf1, intTag2, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 2, 2, 3 , Ar, 25000000.0, Ir, geotraf3)   #rigid
    op.element('zeroLength', 3, 3, 4, '-mat', matIDR, matIDR, matID8, '-dir', 1, 2, 3) #Joint
    op.element('zeroLength', 4, 4, 5, '-mat', matIDR, matIDR, matID8, '-dir', 1, 2, 3) #Joint
    op.element('elasticBeamColumn', 5, 5, 6 , Ar, 25000000.0, Ir, geotraf3)   #rigid
    op.element('forceBeamColumn', 6, 6, 7, geotraf2, intTag3, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 7, 7, 8 , Ar, 25000000.0, Ir, geotraf3)   #rigid
    op.element('zeroLength', 8, 8, 9, '-mat', matIDR, matIDR, matID6, '-dir', 1, 2, 3) #Joint

    op.element('forceBeamColumn', 9, 10, 11, geotraf1, intTag4, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 10, 11, 12 , Ar, 25000000.0, Ir, geotraf3)   #rigid
    op.element('zeroLength', 11, 12, 13, '-mat', matIDR, matIDR, matID9, '-dir', 1, 2, 3) #Joint
    op.element('zeroLength', 12, 13, 14, '-mat', matIDR, matIDR, matID9, '-dir', 1, 2, 3) #Joint
    op.element('elasticBeamColumn', 13, 14, 15 , Ar, 25000000.0, Ir, geotraf3)   #rigid
    op.element('forceBeamColumn', 14, 15, 16, geotraf2, intTag5, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 15, 16, 17 , Ar, 25000000.0, Ir, geotraf3)   #rigid
    op.element('zeroLength', 16, 17, 18, '-mat', matIDR, matIDR, matID7, '-dir', 1, 2, 3) #Joint

    op.element('forceBeamColumn', 17, 19, 20, geotraf1, intTag4, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 18, 20, 21 , Ar, 25000000.0, Ir, geotraf3)   #rigid
    op.element('zeroLength', 19, 21, 22, '-mat', matIDR, matIDR, matID9, '-dir', 1, 2, 3) #Joint
    op.element('zeroLength', 20, 22, 23, '-mat', matIDR, matIDR, matID9, '-dir', 1, 2, 3) #Joint
    op.element('elasticBeamColumn', 21, 23, 24 , Ar, 25000000.0, Ir, geotraf3)   #rigid
    op.element('forceBeamColumn', 22, 24, 25, geotraf2, intTag5, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 23, 25, 26 , Ar, 25000000.0, Ir, geotraf3)   #rigid
    op.element('zeroLength', 24, 26, 27, '-mat', matIDR, matIDR, matID7, '-dir', 1, 2, 3) #Joint

    op.element('forceBeamColumn', 25, 28, 29, geotraf1, intTag4, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 26, 29, 30 , Ar, 25000000.0, Ir, geotraf3)   #rigid
    op.element('zeroLength', 27, 30, 31, '-mat', matIDR, matIDR, matID9, '-dir', 1, 2, 3) #Joint
    op.element('zeroLength', 28, 31, 32, '-mat', matIDR, matIDR, matID9, '-dir', 1, 2, 3) #Joint
    op.element('elasticBeamColumn', 29, 32, 33 , Ar, 25000000.0, Ir, geotraf3)   #rigid
    op.element('forceBeamColumn', 30, 33, 34, geotraf2, intTag5, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 31, 34, 35 , Ar, 25000000.0, Ir, geotraf3)   #rigid
    op.element('zeroLength', 32, 35, 36, '-mat', matIDR, matIDR, matID7, '-dir', 1, 2, 3) #Joint

    op.element('forceBeamColumn', 33, 37, 38, geotraf1, intTag2, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 34, 38, 39 , Ar, 25000000.0, Ir, geotraf3)   #rigid
    op.element('zeroLength', 35, 39, 40, '-mat', matIDR, matIDR, matID8, '-dir', 1, 2, 3) #Joint
    op.element('zeroLength', 36, 40, 41, '-mat', matIDR, matIDR, matID8, '-dir', 1, 2, 3) #Joint
    op.element('elasticBeamColumn', 37, 41, 42 , Ar, 25000000.0, Ir, geotraf3)   #rigid
    op.element('forceBeamColumn', 38, 42, 43, geotraf2, intTag3, '-iter', 100, 1e-12) #Column
    op.element('elasticBeamColumn', 39, 43, 44 , Ar, 25000000.0, Ir, geotraf3)   #rigid
    op.element('zeroLength', 40, 44, 45, '-mat', matIDR, matIDR, matID6, '-dir', 1, 2, 3) #Joint

    #Beams
    #1st story

    op.element('elasticBeamColumn', 41, 4, 46 , Ar, 25000000.0, Ir, geotraf3)
    op.element('forceBeamColumn', 42, 46, 47, geotraf3, intTag1, '-iter', 1000, 1e-12) #Beam
    op.element('elasticBeamColumn', 43, 47, 13 , Ar, 25000000.0, Ir, geotraf3)
    op.element('elasticBeamColumn', 44, 13, 48 , Ar, 25000000.0, Ir, geotraf3)
    op.element('forceBeamColumn', 45, 48, 49, geotraf3, intTag1, '-iter', 1000, 1e-12) #Beam
    op.element('elasticBeamColumn', 46, 49, 22 , Ar, 25000000.0, Ir, geotraf3)
    op.element('elasticBeamColumn', 47, 22, 50 , Ar, 25000000.0, Ir, geotraf3)
    op.element('forceBeamColumn', 48, 50, 51, geotraf3, intTag1, '-iter', 1000, 1e-12) #Beam
    op.element('elasticBeamColumn', 49, 51, 31 , Ar, 25000000.0, Ir, geotraf3)
    op.element('elasticBeamColumn', 50, 31, 52 , Ar, 25000000.0, Ir, geotraf3)
    op.element('forceBeamColumn', 51, 52, 53, geotraf3, intTag1, '-iter', 1000, 1e-12) #Beam
    op.element('elasticBeamColumn', 52, 53, 40 , Ar, 25000000.0, Ir, geotraf3)


    #2nd story
    op.element('elasticBeamColumn', 53, 9, 54 , Ar, 25000000.0, Ir, geotraf3)
    op.element('forceBeamColumn', 54, 54, 55, geotraf3, intTag1, '-iter', 1000, 1e-12) #Beam
    op.element('elasticBeamColumn', 55, 55, 18 , Ar, 25000000.0, Ir, geotraf3)
    op.element('elasticBeamColumn', 56, 18, 56 , Ar, 25000000.0, Ir, geotraf3)
    op.element('forceBeamColumn', 57, 56, 57, geotraf3, intTag1, '-iter', 1000, 1e-12) #Beam
    op.element('elasticBeamColumn', 58, 57, 27 , Ar, 25000000.0, Ir, geotraf3)
    op.element('elasticBeamColumn', 59, 27, 58 , Ar, 25000000.0, Ir, geotraf3)
    op.element('forceBeamColumn', 60, 58, 59, geotraf3, intTag1, '-iter', 1000, 1e-12) #Beam
    op.element('elasticBeamColumn', 61, 59, 36 , Ar, 25000000.0, Ir, geotraf3)
    op.element('elasticBeamColumn', 62, 36, 60 , Ar, 25000000.0, Ir, geotraf3)
    op.element('forceBeamColumn', 63, 60, 61, geotraf3, intTag1, '-iter', 1000, 1e-12) #Beam
    op.element('elasticBeamColumn', 64, 61, 45 , Ar, 25000000.0, Ir, geotraf3)


    op.element('zeroLength', 65, 3, 5,   '-mat', matIDR, matIDR, '-dir', 2, 3)
    op.element('zeroLength', 66, 12, 14, '-mat', matIDR, matIDR, '-dir', 2, 3)
    op.element('zeroLength', 67, 21, 23, '-mat', matIDR, matIDR, '-dir', 2, 3)
    op.element('zeroLength', 68, 30, 32, '-mat', matIDR, matIDR, '-dir', 2, 3)
    op.element('zeroLength', 69, 39, 41, '-mat', matIDR, matIDR, '-dir', 2, 3)



    # 8th step: Apply of load and gravity with static analysis

    # Concentrated weight on nodes
    Wint = -252
    Wext = -126

    op.timeSeries('Constant', 1)
    op.pattern('Plain', 1, 1)

    op.load(4, 0, Wext, 0)
    op.load(9, 0, Wext, 0)

    op.load(13, 0,  Wint, 0)
    op.load(18, 0, Wint, 0)

    op.load(22, 0,  Wint, 0)
    op.load(27, 0, Wint, 0)

    op.load(31, 0,  Wint, 0)
    op.load(36, 0, Wint, 0)

    op.load(40, 0,  Wext, 0)
    op.load(45, 0,  Wext, 0)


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
    nEigenJ = 2		# mode 2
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


    op.recorder('Node', '-file', direc+'/FloorAcc_'+str(gm+1)+'.txt', '-timeSeries', IDTimeSeries, '-time', '-node', 4, 9, '-dof', 1, 'accel')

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
