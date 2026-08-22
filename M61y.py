#Piping system layout 
# N, mm, s
import openseespy.opensees as op
import vfo.vfo as vfo
import os
import numpy as np
import matplotlib.pyplot as plt
import time
import scipy as scp




op.wipe()

print('Model generation started...')

nt = 2

direc = './ResultsM61y/s1BS'+str(nt)+'storey'

if(os.path.isdir(direc)==False):
    os.makedirs(direc)
    
for gm in range(150):
    for floor in range(1,nt+1): 
        op.model('basic', '-ndm', 2, '-ndf', 3) 

        nodefix = 1
        nodefree = 2

        mass = [21.9, 21.9, 0] 
        Gamma = 0.95
        DispShape = [0.69,0.79,0.95,0.87,0.87,0.86,1.0,1.39,1.35,1.3,0.87,1]
        nT = 10
        nL = 12

        op.node(nodefix, 0.0, 0.0)
        op.node(nodefree, 0.0, 0.0, '-mass', *mass)

        op.fix(nodefix, 1, 1, 1)


        #SteelTnd Stiff PR
        #parameters for C-TPS-L
        LePf1 = 600 #floating point values defining force points on the positive response envelope
        LePf2  = 7500.0 #floating point values defining force points on the positive response envelope
        LePf3 = 10000.0 #floating point values defining force points on the positive response envelope
        LePf4 = 11500.0 #floating point values defining force points on the positive response envelope
        LePd1 = 0.1 #floating point values defining deformation points on the positive response envelope
        LePd2 = 12.0 #floating point values defining deformation points on the positive response envelope
        LePd3 = 24.0 #floating point values defining deformation points on the positive response envelope
        LePd4 = 61.0 #floating point values defining deformation points on the positive response envelope
        LeNf1 = -600.0 #floating point values defining force points on the negative response envelope
        LeNf2 = -7500.0 #floating point values defining force points on the negative response envelope
        LeNf3 = -10000.0 #floating point values defining force points on the negative response envelope
        LeNf4 = -11500.0 #floating point values defining force points on the negative response envelope
        LeNd1 = -0.1 #floating point values defining deformation points on the negative response envelope
        LeNd2 = -12 #floating point values defining deformation points on the negative response envelope
        LeNd3 = -24 #floating point values defining deformation points on the negative response envelope
        LeNd4 = -61.0 #floating point values defining deformation points on the negative response envelope
        LrDispP = 0.1 #floating point value defining the ratio of the deformationTt which reloading occurs to the maximum historic deformation demand
        LrForceP = 0.45 #floating point value defining the ratio of the forceTt which reloading begins to force corresponding to the maximum historic deformation demand
        LuForceP = -0.4 #floating point value defining the ratio of strength developed upon unloading from negative load to the maximum strength developed under monotonic loading
        LrDispN = 0.1 #floating point value defining the ratio of the deformationTt which reloading occurs to the minimum historic deformation demand
        LrForceN = 0.45 #floating point value defining the ratio of the forceTt which reloading begins to force corresponding to the minimum historic deformation demand
        LuForceN = -0.4 #floating point value defining the ratio of strength developed upon unloading from negative load to the minimum strength developed under monotonic loading
        LgK1 = 0.0 #floating point values controlling cyclic degradation model for unloading stiffness degradation
        LgK2 = 0.0 #floating point values controlling cyclic degradation model for unloading stiffness degradation
        LgK3 = 0.0 #floating point values controlling cyclic degradation model for unloading stiffness degradation
        LgK4 = 0.0 #floating point values controlling cyclic degradation model for unloading stiffness degradation
        LgKLim = 0.0 #floating point values controlling cyclic degradation model for unloading stiffness degradation
        LgD1 = 0.0 #floating point values controlling cyclic degradation model for reloading stiffness degradation
        LgD2 = 0.0 #floating point values controlling cyclic degradation model for reloading stiffness degradation
        LgD3 = 0.0 #floating point values controlling cyclic degradation model for reloading stiffness degradation
        LgD4 = 0.0 #floating point values controlling cyclic degradation model for reloading stiffness degradation
        LgDLim = 0.0 #floating point values controlling cyclic degradation model for reloading stiffness degradation
        LgF1 = 0.0 #floating point values controlling cyclic degradation model for strength degradation
        LgF2 = 0.0 #floating point values controlling cyclic degradation model for strength degradation
        LgF3 = 0.0 #floating point values controlling cyclic degradation model for strength degradation
        LgF4 = 0.0 #floating point values controlling cyclic degradation model for strength degradation
        LgFLim = 0.0 #floating point values controlling cyclic degradation model for strength degradation
        LgE = 10.0 #floating point value used to define maximum energy dissipation under cyclic loading. Total energy dissipation capacity is definedTs this factor multiplied by the energy dissipated under monotonic loading.
        LdmgType = "cycle" #string to indicate type of damage (option: "cycle", "energy"		

        #parameters for C-TPS-T
        TePf1 = 600 #floating point values defining force points on the positive response envelope
        TePf2 = 6000 #floating point values defining force points on the positive response envelope
        TePf3 = 9000 #floating point values defining force points on the positive response envelope
        TePf4 = 9100 #floating point values defining force points on the positive response envelope
        TePd1 = 0.1 #floating point values defining deformation points on the positive response envelope
        TePd2 = 10.0 #floating point values defining deformation points on the positive response envelope
        TePd3 = 17.0 #floating point values defining deformation points on the positive response envelope
        TePd4 = 36.0 #floating point values defining deformation points on the positive response envelope
        TeNf1 = -600 #floating point values defining force points on the negative response envelope
        TeNf2 = -6000 #floating point values defining force points on the negative response envelope
        TeNf3 = -9000 #floating point values defining force points on the negative response envelope
        TeNf4 = -9100 #floating point values defining force points on the negative response envelope
        TeNd1 = -0.1 #floating point values defining deformation points on the negative response envelope
        TeNd2 = -10.0 #floating point values defining deformation points on the negative response envelope
        TeNd3 = -17.0 #floating point values defining deformation points on the negative response envelope
        TeNd4 = -36.0 #floating point values defining deformation points on the negative response envelope
        TrDispP = 0.1 #floating point value defining the ratio of the deformationTt which reloading occurs to the maximum historic deformation demand
        TrForceP = 0.4 #floating point value defining the ratio of the forceTt which reloading begins to force corresponding to the maximum historic deformation demand
        TuForceP = -0.3 #floating point value defining the ratio of strength developed upon unloading from negative load to the maximum strength developed under monotonic loading
        TrDispN = 0.1 #floating point value defining the ratio of the deformationTt which reloading occurs to the minimum historic deformation demand
        TrForceN = 0.4 #floating point value defining the ratio of the forceTt which reloading begins to force corresponding to the minimum historic deformation demand
        TuForceN = -0.3 #floating point value defining the ratio of strength developed upon unloading from negative load to the minimum strength developed under monotonic loading
        TgK1 = 0.0 #floating point values controlling cyclic degradation model for unloading stiffness degradation
        TgK2 = 0.0 #floating point values controlling cyclic degradation model for unloading stiffness degradation
        TgK3 = 0.0 #floating point values controlling cyclic degradation model for unloading stiffness degradation
        TgK4 = 0.0 #floating point values controlling cyclic degradation model for unloading stiffness degradation
        TgKLim = 0.0 #floating point values controlling cyclic degradation model for unloading stiffness degradation
        TgD1 = 0.0 #floating point values controlling cyclic degradation model for reloading stiffness degradation
        TgD2 = 0.0 #floating point values controlling cyclic degradation model for reloading stiffness degradation
        TgD3 = 0.0 #floating point values controlling cyclic degradation model for reloading stiffness degradation
        TgD4 = 0.0 #floating point values controlling cyclic degradation model for reloading stiffness degradation
        TgDLim = 0.0 #floating point values controlling cyclic degradation model for reloading stiffness degradation
        TgF1 = 0.0 #floating point values controlling cyclic degradation model for strength degradation
        TgF2 = 0.0 #floating point values controlling cyclic degradation model for strength degradation
        TgF3 = 0.0 #floating point values controlling cyclic degradation model for strength degradation
        TgF4 = 0.0 #floating point values controlling cyclic degradation model for strength degradation
        TgFLim = 0.0 #floating point values controlling cyclic degradation model for strength degradation
        TgE = 10.0 #floating point value used to define maximum energy dissipation under cyclic loading. Total energy dissipation capacity is definedTs this factor multiplied by the energy dissipated under monotonic loading.
        TdmgType = "cycle" #string to indicate type of damage (option: "cycle", "energy"

        matLong1 = 10
        matLong2 = 5
        matTran = [20,30,40,50,60,70,80,90,100,110]

        op.uniaxialMaterial('Pinching4', matLong1,1*nL*LePf1, LePd1/(Gamma*DispShape[-1]), 1*nL*LePf2, LePd2/(Gamma*DispShape[-1]), 1*nL*LePf3, LePd3/(Gamma*DispShape[-1]), 1*nL*LePf4, LePd4/(Gamma*DispShape[-1]), 
                                1*nL*LeNf1, LeNd1/(Gamma*DispShape[-1]), 1*nL*LeNf2, LeNd2/(Gamma*DispShape[-1]), 1*nL*LeNf3, LeNd3/(Gamma*DispShape[-1]),1*nL*LeNf4, LeNd4/(Gamma*DispShape[-1]), 
                                LrDispP, LrForceP, LuForceP, LrDispN, LrForceN, LuForceN, LgK1, LgK2, LgK3, LgK4, LgKLim, LgD1, LgD2, LgD3, LgD4, LgDLim, LgF1, LgF2, LgF3, LgF4, LgFLim, LgE, LdmgType)
        '''
        op.uniaxialMaterial('Pinching4', matLong2, 0.5*nL*LePf1, LePd1/(Gamma*DispShape[-2]), 0.5*nL*LePf2, LePd2/(Gamma*DispShape[-2]), 0.5*nL*LePf3, LePd3/(Gamma*DispShape[-2]), 0.5*nL*LePf4, LePd4/(Gamma*DispShape[-2]), 
                                0.5*nL*LeNf1, LeNd1/(Gamma*DispShape[-2]), 0.5*nL*LeNf2, LeNd2/(Gamma*DispShape[-2]), 0.5*nL*LeNf3, LeNd3/(Gamma*DispShape[-2]), 0.5*nL*LeNf4, LeNd4/(Gamma*DispShape[-2]), 
                                LrDispP, LrForceP, LuForceP, LrDispN, LrForceN, LuForceN, LgK1, LgK2, LgK3, LgK4, LgKLim, LgD1, LgD2, LgD3, LgD4, LgDLim, LgF1, LgF2, LgF3, LgF4, LgFLim, LgE, LdmgType)
        '''   
        for i in range(nT):
            op.uniaxialMaterial('Pinching4', matTran[i], TePf1, TePd1/(Gamma*DispShape[i]), TePf2, TePd2/(Gamma*DispShape[i]), TePf3, TePd3/(Gamma*DispShape[i]), TePf4, TePd4/(Gamma*DispShape[i]), 
                                 TeNf1, TeNd1/(Gamma*DispShape[i]), TeNf2, TeNd2/(Gamma*DispShape[i]), TeNf3, TeNd3/(Gamma*DispShape[i]), TeNf4, TeNd4/(Gamma*DispShape[i]), 
                                 TrDispP, TrForceP, TuForceP, TrDispN, TrForceN, TuForceN, TgK1, TgK2, TgK3, TgK4, TgKLim, TgD1, TgD2, TgD3, TgD4, TgDLim, TgF1, TgF2, TgF3, TgF4, TgFLim, TgE, TdmgType)
        
        matTot = 1000
        op.uniaxialMaterial('Parallel', matTot, matLong1, matTran[0], matTran[1],matTran[2],matTran[3],matTran[4],matTran[5],matTran[6],matTran[7],matTran[8],matTran[9])
        
        
        matRig = 4
        op.uniaxialMaterial('Elastic', 	 matRig,	10e12)
            
        #matTot = 30
        #op.uniaxialMaterial('Parallel', matTot, matLong, matTran)

        eleID1 = 1
        op.element('zeroLength', eleID1, nodefix, nodefree, '-mat', matTot, matRig, matRig, '-dir', 1, 2, 3)
        
        W = mass[1]*9805

        op.timeSeries('Constant', 1)
        op.pattern('Plain', 1, 1)

        op.load(nodefree, 0, W, 0)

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
        

        omega = []
        freq =  []
        T = []

        lamb = op.eigen(1)


        for lam in lamb:
            omega.append((lam)**0.5)
            freq.append((lam)**0.5/(2*np.pi))
            T.append((2*np.pi)/(lam)**0.5)

        for t in range(len(T)):
            print('T'+str(t+1)+' = '+str(T[t])+' s')
            
        
        xDamp = 0.02					# damping ratio
        MpropSwitch = 0.0
        KcurrSwitch = 1.0
        KcommSwitch = 0.0
        KinitSwitch = 0.0

        alphaM = MpropSwitch*xDamp*(2*omega[0]) # M-prop. damping; D = alphaM*M
        betaKcurr = KcurrSwitch*2*xDamp/(omega[0])        	# current-K;      +beatKcurr*KCurrent
        betaKcomm = KcommSwitch*2*xDamp/(omega[0])   		# last-committed K;   +betaKcomm*KlastCommitt
        betaKinit = KinitSwitch*2*xDamp/(omega[0])         # initial-K;     +beatKinit*Kini

        op.rayleigh(alphaM, betaKcurr, betaKinit, betaKcomm)   

        #Run Dynamic Nonlinear time history analysis 
        print('Running NLTH Analysis, GM '+str(gm+1)+'...')


        facc = np.loadtxt('C:/Users/rmeri/Documents/UCL/Surrogate_Modelling/RCFrames/ResultsS'+str(nt)+'/FloorAcc_'+str(gm+1)+'.txt')


        print('Running Floor '+str(floor)+'...')
        acc = 1000*facc[:,floor]
        dts = facc[0,0]

        Npts = len(acc)

        dta = dts
        TmaxAnalysis = dts*Npts
        GMfatt =  1

        IDLoadTag = 100
        IDTimeSeries = 1000


        #Define time series
        op.timeSeries('Path',IDTimeSeries,'-dt',dts,'-values',*acc,'-factor',GMfatt,'-prependZero')


        op.recorder('Node', '-file', direc+'/Disp_GM'+str(gm+1)+'_Floor'+str(floor)+'.txt', '-time', '-node', nodefree, '-dof', 1, 'disp')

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

        ok =  op.analyze(Npts, dta)         # actually perform analysis; returns ok=0 if analysis was successful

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
                    op.test('EnergyIncr', 1.0e-6, 100000, 0)
                    op.algorithm('Newton', '-initial')
                    ok = op.analyze(1, dta)
                    op.test('EnergyIncr', Tol, 50)
                    op.algorithm('Newton')
                if(ok != 0):
                    print("Trying Broyden ..")
                    op.test('EnergyIncr', 1.0e-6, 100000,  0)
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
                    op.algorithm('KrylovNewton') 
                    ok = op.analyze(1, dta)
                    op.algorithm('Newton')      

        print("Floor Motion Done. End Time:"+str(op.getTime()))
        op.wipe()
