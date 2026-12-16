# --------------------------------------------------------------------------------------------------
# Hilti model - FormSS2_2
# Created by:  Eucentre, European Centre for Training and Research in Earthquake Engineering, 2017
# Units: Newton, millimeter, seconds
# Teamwork: Brunesi E., Gabbianelli G., Perrone D.
	set LunitTXT "mm";			# define basic-unit text for output
###################################################################################################
#          Set Up & Source Definition									  
###################################################################################################
	wipe all;							# clear memory of past model definitions
	model BasicBuilder -ndm 2 -ndf 3;	# Define the model builder, ndm = #dimension, ndf = #dofs
###################################################################################################
#          Define Analysis Type	
###################################################################################################
	set dataDir SS2-Output;	# name of output folder
	file mkdir $dataDir;						# create output folder
###################################################################################################
#          Define Building Geometry, Nodes, and Constraints											  
###################################################################################################
# define structure-geometry parameters
# define nodes and assign masses to beam-column intersections of frame
	# command:  node nodeID xcoord ycoord -mass mass_dof1 mass_dof2 mass_dof3
	node 1 0.0 0.0;

# define extra nodes for plastic hinge rotational springs
	node 2 0.0 0.0;

# assign boundary condidtions 
	# command:  fix nodeID dxFixity dyFixity rzFixity
	# fixity values: 1 = constrained; 0 = unconstrained
	fix 1 1 1 1;

# set up geometric transformations of element
	set PDeltaTransf 1;
	geomTransf PDelta $PDeltaTransf; 	# PDelta transformation

###################################################################################################
#          Define Translational Springs												
###################################################################################################
# define translational spring properties and create spring elements
# Create uniaxial material that represents a 'pinched' load-deformation response and exhibits 
# degradation under cyclic loading. Cyclic degradation of strength and stiffness occurs in three ways: 
# unloading stiffness degradation, reloading stiffness degradation, strength degradation.
#
	# input values for springs
	
#$matTag	integer tag identifying material

set ePf1 600.0; #600
set ePf2 7500.0; #floating point values defining force points on the positive response envelope
set ePf3 10000.0; #floating point values defining force points on the positive response envelope
set ePf4 11500.0; #floating point values defining force points on the positive response envelope
set ePd1 0.1; #0.1
set ePd2 12.0; #floating point values defining deformation points on the positive response envelope
set ePd3 24.0; #floating point values defining deformation points on the positive response envelope
set ePd4 61.0; #floating point values defining deformation points on the positive response envelope
set eNf1 -600.0; #floating point values defining force points on the negative response envelope
set eNf2 -7500.0; #floating point values defining force points on the negative response envelope
set eNf3 -10000.0; #floating point values defining force points on the negative response envelope
set eNf4 -11500.0; #floating point values defining force points on the negative response envelope
set eNd1 -0.1; #floating point values defining deformation points on the negative response envelope
set eNd2 -12.0; #floating point values defining deformation points on the negative response envelope
set eNd3 -24.0; #floating point values defining deformation points on the negative response envelope
set eNd4 -61.0; #floating point values defining deformation points on the negative response envelope
set rDispP 0.10;
set rForceP 0.45;
set uForceP -0.4;
set rDispN 0.10;
set rForceN 0.45;
set uForceN -0.4;
set gK1 0.0; #floating point values controlling cyclic degradation model for unloading stiffness degradation
set gK2 0.0; #floating point values controlling cyclic degradation model for unloading stiffness degradation
set gK3 0.0; #floating point values controlling cyclic degradation model for unloading stiffness degradation
set gK4 0.0; #floating point values controlling cyclic degradation model for unloading stiffness degradation
set gKLim 0.0; #floating point values controlling cyclic degradation model for unloading stiffness degradation
set gD1 0.0; #floating point values controlling cyclic degradation model for reloading stiffness degradation
set gD2 0.0; #floating point values controlling cyclic degradation model for reloading stiffness degradation
set gD3 0.0; #floating point values controlling cyclic degradation model for reloading stiffness degradation
set gD4 0.0; #floating point values controlling cyclic degradation model for reloading stiffness degradation
set gDLim 0.0; #floating point values controlling cyclic degradation model for reloading stiffness degradation
set gF1 0.0; #floating point values controlling cyclic degradation model for strength degradation
set gF2 0.0; #floating point values controlling cyclic degradation model for strength degradation
set gF3 0.0; #floating point values controlling cyclic degradation model for strength degradation
set gF4 0.0; #floating point values controlling cyclic degradation model for strength degradation
set gFLim 0.0; #floating point values controlling cyclic degradation model for strength degradation
set gE 10.0; #floating point value used to define maximum energy dissipation under cyclic loading. Total energy dissipation capacity is defined as this factor multiplied by the energy dissipated under monotonic loading.
set dmgType "cycle"; #string to indicate type of damage (option: "cycle", "energy")

# define springs
	# Create the zero length element
	set eleID 5;
	set nodeR 1;
	set nodeC 2;
	uniaxialMaterial Pinching4 $eleID $ePf1 $ePd1 $ePf2 $ePd2 $ePf3 $ePd3 $ePf4 $ePd4 $eNf1 $eNd1 $eNf2 $eNd2 $eNf3 $eNd3 $eNf4 $eNd4 $rDispP $rForceP $uForceP $rDispN $rForceN $uForceN $gK1 $gK2 $gK3 $gK4 $gKLim $gD1 $gD2 $gD3 $gD4 $gDLim $gF1 $gF2 $gF3 $gF4 $gFLim $gE $dmgType
	element zeroLength $eleID $nodeR $nodeC -mat $eleID -dir 2
# Constrain the translational DOF with a multi-point constraint
#			retained constrained DOF_1 DOF_2 ... DOF_n
	equalDOF    $nodeR     $nodeC     1     3
	# create region for springs
	# command: region $regionID -ele $ele_1_ID $ele_2_ID...
	region 1 -ele 5;
	puts "Model Built"
	
	
############################################################################
#              Recorders					                			   
############################################################################
# record base axial reactions
	recorder Node -file $dataDir/Vbase.out -node 1 -dof 2 reaction;
	
# record spring forces in global coordinates 
	recorder Element -file $dataDir/Flink5.out -ele 5 force;
	
# record response history of all springs (one file for force, one for deformation)
	recorder Element -file $dataDir/force-Hist.out -region 1 force;
	recorder Element -file $dataDir/def-Hist.out -region 1 deformation;


# we need to set up parameters that are particular to the model.
set IDctrlNode 2;				# node where displacement is read for displacement control
set IDctrlDOF 2;				# degree of freedom of displacement read for displacement contro
# characteristics of cyclic analysis	
set iDmax "1.74 2.44 3.417 4.784 6.698 9.377 13.128 18.379 25.73 36.023 47.736 60.85";		# vector of displacement-cycle peaks, in terms of storey drift ratio
#set iDmax "60.85"
set Dincr [expr 0.1];			# displacement increment for pushover. you want this to be very small, but not too small to slow down the analysis
set Fact 1.0;				# scale drift ratio for displacement cycles
set CycleType Full;				# you can do Full / Push / Half cycles with the proc
set Ncycles 2;				# specify the number of cycles at each peak

# create load pattern for loading/unloading
set Hload [expr 1.0];			# define the load
set iPushNode "2";				# define nodes where load is applied in static analysis
pattern Plain 200 Linear {;			# define load pattern -- generalized
	foreach PushNode $iPushNode {
		load $PushNode 0.0 $Hload 0.0
	}
}


set fmt1 "%s Cyclic analysis: CtrlNode %.3i, dof %.1i, Disp=%.4f %s";	# format for screen/file output of DONE/PROBLEM analysis
foreach Dmax $iDmax {
	set Dincr [expr $Dmax/10];
	source LibAnalysisStaticParameters.tcl;
	source LibGeneratePeaks.tcl
	set iDstep [GeneratePeaks $Dmax $Dincr $CycleType $Fact];	# this proc is defined above
	for {set i 1} {$i <= $Ncycles} {incr i 1} {
		set zeroD 0
		set D0 0.0
		foreach Dstep $iDstep {
			set D1 $Dstep
			set Dincr [expr $D1 - $D0]
			integrator DisplacementControl  $IDctrlNode $IDctrlDOF $Dincr
			analysis Static
			# ----------------------------------------------first analyze command------------------------
			set ok [analyze 1]
			# ----------------------------------------------if convergence failure-------------------------
			if {$ok != 0} {
				# if analysis fails, we try some other stuff
				# performance is slower inside this loop	global maxNumIterStatic;	    # max no. of iterations performed before "failure to converge" is ret'd
				if {$ok != 0} {
					puts "Trying Newton with Initial Tangent .."
					test NormDispIncr   $Tol 2000 0
					algorithm Newton -initial
					set ok [analyze 1]
					test $testTypeStatic $TolStatic      $maxNumIterStatic    0
					algorithm $algorithmTypeStatic
				}
				if {$ok != 0} {
					puts "Trying Broyden .."
					algorithm Broyden 8
					set ok [analyze 1 ]
					algorithm $algorithmTypeStatic
				}
				if {$ok != 0} {
					puts "Trying NewtonWithLineSearch .."
					algorithm NewtonLineSearch 0.8 
					set ok [analyze 1]
					algorithm $algorithmTypeStatic
				}
				if {$ok != 0} {
					set putout [format $fmt1 "PROBLEM" $IDctrlNode $IDctrlDOF [nodeDisp $IDctrlNode $IDctrlDOF] $LunitTXT]
					puts $putout
					return -1
				}; # end if
			}; # end if
			# -----------------------------------------------------------------------------------------------------
			set D0 $D1;			# move to next step
		}; # end Dstep
	};		# end i
};	# end of iDmaxCycl
# -----------------------------------------------------------------------------------------------------
if {$ok != 0 } {
	puts [format $fmt1 "PROBLEM" $IDctrlNode $IDctrlDOF [nodeDisp $IDctrlNode $IDctrlDOF] $LunitTXT]
} else {
	puts [format $fmt1 "DONE"  $IDctrlNode $IDctrlDOF [nodeDisp $IDctrlNode $IDctrlDOF] $LunitTXT]
}
