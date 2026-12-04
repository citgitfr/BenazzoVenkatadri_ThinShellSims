1

   Abaqus 2026                                  Date 11-Nov-2026   Time 08:57:19
   For use by CAL TECH under license from Dassault Systemes or its subsidiary.

                                                                                 
                                                                                 
 STEP    1     INCREMENT     1     STEP TIME    0.00    


                        S T E P       1     S T A T I C   A N A L Y S I S


                                                                                          

     AUTOMATIC LOAD CONTROL WITH -
          A SUGGESTED INITIAL INCREMENT IN ARC LENGTH           0.100    
          AND A TOTAL ARC LENGTH SCALE FACTOR OF                 1.00    
          THE MINIMUM ARC LENGTH INCREMENT ALLOWED IS           1.000E-08
          THE MAXIMUM ARC LENGTH INCREMENT ALLOWED IS           0.100    

     LINEAR EQUATION SOLVER TYPE         DIRECT SPARSE

     MODIFIED RIKS METHOD IS USED - AMPLITUDE REFERENCES ARE IGNORED

     THE STEP ENDS WHEN LOAD PROPORTIONALITY FACTOR EXCEEDS    2.00    

 CONVERGENCE TOLERANCE PARAMETERS FOR FORCE    
     CRITERION FOR RESIDUAL FORCE     FOR A NONLINEAR PROBLEM          5.000E-03
     CRITERION FOR DISP.    CORRECTION IN A NONLINEAR PROBLEM          1.000E-02
     INITIAL VALUE OF TIME AVERAGE FORCE                               1.000E-02
     AVERAGE FORCE     IS TIME AVERAGE FORCE    
     ALTERNATE CRIT. FOR RESIDUAL FORCE     FOR A NONLINEAR PROBLEM    2.000E-02
     CRITERION FOR ZERO FORCE     RELATIVE TO TIME AVRG. FORCE         1.000E-05
     CRITERION FOR RESIDUAL FORCE     WHEN THERE IS ZERO FLUX          1.000E-05
     CRITERION FOR DISP.    CORRECTION WHEN THERE IS ZERO FLUX         1.000E-03
     CRITERION FOR RESIDUAL FORCE     FOR A LINEAR INCREMENT           1.000E-08
     FIELD CONVERSION RATIO                                             1.00    
     CRITERION FOR ZERO FORCE     REL. TO TIME AVRG. MAX. FORCE        1.000E-05
     CRITERION FOR ZERO DISP.    RELATIVE TO CHARACTERISTIC LENGTH     1.000E-08

 CONVERGENCE TOLERANCE PARAMETERS FOR MOMENT   
     CRITERION FOR RESIDUAL MOMENT    FOR A NONLINEAR PROBLEM          5.000E-03
     CRITERION FOR ROTATION CORRECTION IN A NONLINEAR PROBLEM          1.000E-02
     INITIAL VALUE OF TIME AVERAGE MOMENT                              1.000E-02
     AVERAGE MOMENT    IS TIME AVERAGE MOMENT   
     ALTERNATE CRIT. FOR RESIDUAL MOMENT    FOR A NONLINEAR PROBLEM    2.000E-02
     CRITERION FOR ZERO MOMENT    RELATIVE TO TIME AVRG. MOMENT        1.000E-05
     CRITERION FOR RESIDUAL MOMENT    WHEN THERE IS ZERO FLUX          1.000E-05
     CRITERION FOR ROTATION CORRECTION WHEN THERE IS ZERO FLUX         1.000E-03
     CRITERION FOR RESIDUAL MOMENT    FOR A LINEAR INCREMENT           1.000E-08
     FIELD CONVERSION RATIO                                             1.00    
     CRITERION FOR ZERO MOMENT    REL. TO TIME AVRG. MAX. MOMENT       1.000E-05

     VOLUMETRIC STRAIN COMPATIBILITY TOLERANCE FOR HYBRID SOLIDS       1.000E-05
     AXIAL STRAIN COMPATIBILITY TOLERANCE FOR HYBRID BEAMS             1.000E-05
     TRANS. SHEAR STRAIN COMPATIBILITY TOLERANCE FOR HYBRID BEAMS      1.000E-05
     SOFT CONTACT CONSTRAINT COMPATIBILITY TOLERANCE FOR P>P0          5.000E-03
     SOFT CONTACT CONSTRAINT COMPATIBILITY TOLERANCE FOR P=0.0         0.100    
     CONTACT FORCE ERROR TOLERANCE FOR CONVERT SDI=YES                 1.00    
     DISPLACEMENT COMPATIBILITY TOLERANCE FOR DCOUP ELEMENTS           1.000E-05
     ROTATION COMPATIBILITY TOLERANCE FOR DCOUP ELEMENTS               1.000E-05

 EQUILIBRIUM WILL BE CHECKED FOR SEVERE DISCONTINUITY ITERATIONS

 TIME INCREMENTATION CONTROL PARAMETERS:
     FIRST EQUILIBRIUM ITERATION FOR CONSECUTIVE DIVERGENCE CHECK              4
     EQUILIBRIUM ITERATION AT WHICH LOG. CONVERGENCE RATE CHECK BEGINS         8
     EQUILIBRIUM ITERATION AFTER WHICH ALTERNATE RESIDUAL IS USED              9
     MAXIMUM EQUILIBRIUM ITERATIONS ALLOWED                                   16
     EQUILIBRIUM ITERATION COUNT FOR CUT-BACK IN NEXT INCREMENT               10
     MAXIMUM EQUILIB. ITERS IN TWO INCREMENTS FOR TIME INCREMENT INCREASE      4
     MAXIMUM ITERATIONS FOR SEVERE DISCONTINUITIES                            50
     MAXIMUM ATTEMPTS ALLOWED IN AN INCREMENT                                  5
     MAXIMUM DISCON. ITERS IN TWO INCREMENTS FOR TIME INCREMENT INCREASE      50
     MAXIMUM CONTACT AUGMENTATIONS FOR *SURFACE BEHAVIOR,AUGMENTED LAGRANGE   50
     CUT-BACK FACTOR AFTER DIVERGENCE                                 0.2500    
     CUT-BACK FACTOR FOR TOO SLOW CONVERGENCE                         0.5000    
     CUT-BACK FACTOR AFTER TOO MANY EQUILIBRIUM ITERATIONS            0.7500    
     CUT-BACK FACTOR AFTER TOO MANY SEVERE DISCONTINUITY ITERATIONS   0.2500    
     CUT-BACK FACTOR AFTER PROBLEMS IN ELEMENT ASSEMBLY               0.2500    
     INCREASE FACTOR AFTER TWO INCREMENTS THAT CONVERGE QUICKLY        1.500    
     MAX. TIME INCREMENT INCREASE FACTOR ALLOWED                       1.500    
     MAX. TIME INCREMENT INCREASE FACTOR ALLOWED (DYNAMICS)            1.250    
     MAX. TIME INCREMENT INCREASE FACTOR ALLOWED (DIFFUSION)           2.000    
     MINIMUM TIME INCREMENT RATIO FOR EXTRAPOLATION TO OCCUR          0.1000    
     MAX. RATIO OF TIME INCREMENT TO STABILITY LIMIT                   1.000    
     FRACTION OF STABILITY LIMIT FOR NEW TIME INCREMENT               0.9500    
     TIME INCREMENT INCREASE FACTOR BEFORE A TIME POINT                1.000    
     GLOBAL STABILIZATION CONTROL IS NOT USED

          PRINT OF INCREMENT NUMBER, TIME, ETC., EVERY    1  INCREMENTS

     THE MAXIMUM NUMBER OF INCREMENTS IN THIS STEP IS                    100

          LARGE DISPLACEMENT THEORY WILL BE USED

     LINEAR EXTRAPOLATION WILL BE USED

     CHARACTERISTIC ELEMENT LENGTH      2.18    

     DETAILS REGARDING ACTUAL SOLUTION WAVEFRONT REQUESTED

     DETAILED OUTPUT OF DIAGNOSTICS TO DATABASE REQUESTED

     PRINT OF INCREMENT NUMBER, TIME, ETC., TO THE MESSAGE FILE EVERY     1  INCREMENTS

     COLLECTING MODEL CONSTRAINT INFORMATION FOR OVERCONSTRAINT CHECKS

     COLLECTING STEP CONSTRAINT INFORMATION FOR OVERCONSTRAINT CHECKS


  INCREMENT     1 STARTS. ATTEMPT NUMBER  1
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.7s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     1


 AVERAGE FORCE                      7.889E-02   TIME AVG. FORCE       7.889E-02
 LARGEST SCALED RESIDUAL FORCE     -4.675E-03   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE     -4.675E-03
 LARGEST INCREMENT OF DISP.        -1.470E-02   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -1.470E-02   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
          FORCE     EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.

 AVERAGE MOMENT                     5.177E-05   TIME AVG. MOMENT      5.177E-05
 LARGEST SCALED RESIDUAL MOMENT     1.494E-05   AT NODE          1   DOF  6
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT     1.494E-05
 LARGEST INCREMENT OF ROTATION     -1.946E-04   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION    -1.946E-04   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.7s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     2


 AVERAGE FORCE                      7.889E-02   TIME AVG. FORCE       7.889E-02
 LARGEST SCALED RESIDUAL FORCE     -8.351E-07   AT NODE       3709   DOF  2
   INSTANCE: SHELL-1                                                                         
  CORRESPONDING RESIDUAL FORCE     -8.351E-07
 LARGEST INCREMENT OF DISP.        -1.470E-02   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -1.072E-04   AT NODE       3744   DOF  3
   INSTANCE: SHELL-1                                                                         
          THE FORCE     EQUILIBRIUM EQUATIONS HAVE CONVERGED

 AVERAGE MOMENT                     5.185E-05   TIME AVG. MOMENT      5.185E-05
 LARGEST SCALED RESIDUAL MOMENT    -1.045E-07   AT NODE          1   DOF  5
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT    -1.045E-07
 LARGEST INCREMENT OF ROTATION     -1.952E-04   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION    -1.760E-05   AT NODE       3709   DOF  4
   INSTANCE: SHELL-1                                                                         
          ROTATION CORRECTION TOO LARGE COMPARED TO ROTATION INCREMENT
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.7s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     3


 AVERAGE FORCE                      7.889E-02   TIME AVG. FORCE       7.889E-02
 LARGEST SCALED RESIDUAL FORCE      5.867E-08   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE      5.867E-08
 LARGEST INCREMENT OF DISP.        -1.470E-02   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -1.241E-08   AT NODE       3744   DOF  3
   INSTANCE: SHELL-1                                                                         
          THE FORCE     EQUILIBRIUM EQUATIONS HAVE CONVERGED

 AVERAGE MOMENT                     5.185E-05   TIME AVG. MOMENT      5.185E-05
 LARGEST SCALED RESIDUAL MOMENT    -7.752E-07   AT NODE          2   DOF  6
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT    -7.752E-07
 LARGEST INCREMENT OF ROTATION     -1.952E-04   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION    -2.139E-09   AT NODE       3744   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.7s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     4


 AVERAGE FORCE                      7.889E-02   TIME AVG. FORCE       7.889E-02
 LARGEST SCALED RESIDUAL FORCE     -9.708E-08   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE     -9.708E-08
 LARGEST INCREMENT OF DISP.        -1.470E-02   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -1.477E-11   AT NODE      13122   DOF  2
   INSTANCE: SHELL-1                                                                         
          THE FORCE     EQUILIBRIUM EQUATIONS HAVE CONVERGED

 AVERAGE MOMENT                     5.185E-05   TIME AVG. MOMENT      5.185E-05
 LARGEST SCALED RESIDUAL MOMENT    -3.132E-07   AT NODE          2   DOF  5
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT    -3.132E-07
 LARGEST INCREMENT OF ROTATION     -1.952E-04   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION    -3.865E-12   AT NODE      10178   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.6s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     5


 AVERAGE FORCE                      7.889E-02   TIME AVG. FORCE       7.889E-02
 LARGEST SCALED RESIDUAL FORCE      2.032E-08   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE      2.032E-08
 LARGEST INCREMENT OF DISP.        -1.470E-02   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -1.772E-11   AT NODE       3667   DOF  3
   INSTANCE: SHELL-1                                                                         
          THE FORCE     EQUILIBRIUM EQUATIONS HAVE CONVERGED

 AVERAGE MOMENT                     5.185E-05   TIME AVG. MOMENT      5.185E-05
 LARGEST SCALED RESIDUAL MOMENT     6.588E-07   AT NODE          2   DOF  5
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT     6.588E-07
 LARGEST INCREMENT OF ROTATION     -1.952E-04   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION     4.023E-12   AT NODE      13369   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.8s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     6


 AVERAGE FORCE                      7.889E-02   TIME AVG. FORCE       7.889E-02
 LARGEST SCALED RESIDUAL FORCE     -3.320E-08   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE     -3.320E-08
 LARGEST INCREMENT OF DISP.        -1.470E-02   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.        1.905E-11   AT NODE       3676   DOF  3
   INSTANCE: SHELL-1                                                                         
          THE FORCE     EQUILIBRIUM EQUATIONS HAVE CONVERGED

 AVERAGE MOMENT                     5.185E-05   TIME AVG. MOMENT      5.185E-05
 LARGEST SCALED RESIDUAL MOMENT     6.238E-07   AT NODE          2   DOF  6
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT     6.238E-07
 LARGEST INCREMENT OF ROTATION     -1.952E-04   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION     4.132E-12   AT NODE      29455   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.9s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     7


 AVERAGE FORCE                      7.889E-02   TIME AVG. FORCE       7.889E-02
 LARGEST SCALED RESIDUAL FORCE      1.062E-07   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE      1.062E-07
 LARGEST INCREMENT OF DISP.        -1.470E-02   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -1.480E-11   AT NODE      37145   DOF  2
   INSTANCE: SHELL-1                                                                         
          THE FORCE     EQUILIBRIUM EQUATIONS HAVE CONVERGED

 AVERAGE MOMENT                     5.185E-05   TIME AVG. MOMENT      5.185E-05
 LARGEST SCALED RESIDUAL MOMENT    -4.936E-07   AT NODE          2   DOF  6
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT    -4.936E-07
 LARGEST INCREMENT OF ROTATION     -1.952E-04   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION    -3.754E-12   AT NODE       4815   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  2.0s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     8


 AVERAGE FORCE                      7.889E-02   TIME AVG. FORCE       7.889E-02
 LARGEST SCALED RESIDUAL FORCE     -3.108E-08   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE     -3.108E-08
 LARGEST INCREMENT OF DISP.        -1.470E-02   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -1.304E-11   AT NODE       3779   DOF  3
   INSTANCE: SHELL-1                                                                         
          THE FORCE     EQUILIBRIUM EQUATIONS HAVE CONVERGED

 AVERAGE MOMENT                     5.185E-05   TIME AVG. MOMENT      5.185E-05
 LARGEST SCALED RESIDUAL MOMENT    -1.052E-06   AT NODE          2   DOF  5
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT    -1.052E-06
 LARGEST INCREMENT OF ROTATION     -1.952E-04   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION     3.683E-12   AT NODE       4514   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.


 ***NOTE: THE SOLUTION APPEARS TO BE DIVERGING. CONVERGENCE IS JUDGED UNLIKELY.


  INCREMENT     1 STARTS. ATTEMPT NUMBER  2
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.8s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     1


 AVERAGE FORCE                      1.972E-02   TIME AVG. FORCE       1.972E-02
 LARGEST SCALED RESIDUAL FORCE     -2.922E-04   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE     -2.922E-04
 LARGEST INCREMENT OF DISP.        -3.676E-03   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -3.676E-03   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
          FORCE     EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.

 AVERAGE MOMENT                     1.294E-05   TIME AVG. MOMENT      1.294E-05
 LARGEST SCALED RESIDUAL MOMENT     9.333E-07   AT NODE          1   DOF  6
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT     9.333E-07
 LARGEST INCREMENT OF ROTATION     -4.865E-05   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION    -4.865E-05   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.6s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     2


 AVERAGE FORCE                      1.972E-02   TIME AVG. FORCE       1.972E-02
 LARGEST SCALED RESIDUAL FORCE     -1.271E-08   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE     -1.271E-08
 LARGEST INCREMENT OF DISP.        -3.676E-03   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -6.245E-06   AT NODE       3744   DOF  3
   INSTANCE: SHELL-1                                                                         
          THE FORCE     EQUILIBRIUM EQUATIONS HAVE CONVERGED

 AVERAGE MOMENT                     1.295E-05   TIME AVG. MOMENT      1.295E-05
 LARGEST SCALED RESIDUAL MOMENT    -5.006E-07   AT NODE          2   DOF  6
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT    -5.006E-07
 LARGEST INCREMENT OF ROTATION     -4.868E-05   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION    -1.024E-06   AT NODE       3709   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.6s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     3


 AVERAGE FORCE                      1.972E-02   TIME AVG. FORCE       1.972E-02
 LARGEST SCALED RESIDUAL FORCE      8.840E-08   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE      8.840E-08
 LARGEST INCREMENT OF DISP.        -3.676E-03   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -5.434E-11   AT NODE       3744   DOF  3
   INSTANCE: SHELL-1                                                                         
          THE FORCE     EQUILIBRIUM EQUATIONS HAVE CONVERGED

 AVERAGE MOMENT                     1.295E-05   TIME AVG. MOMENT      1.295E-05
 LARGEST SCALED RESIDUAL MOMENT     6.183E-07   AT NODE          2   DOF  6
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT     6.183E-07
 LARGEST INCREMENT OF ROTATION     -4.868E-05   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION    -9.118E-12   AT NODE       3744   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.6s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     4


 AVERAGE FORCE                      1.972E-02   TIME AVG. FORCE       1.972E-02
 LARGEST SCALED RESIDUAL FORCE     -1.242E-07   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE     -1.242E-07
 LARGEST INCREMENT OF DISP.        -3.676E-03   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -1.683E-11   AT NODE      11270   DOF  2
   INSTANCE: SHELL-1                                                                         
          THE FORCE     EQUILIBRIUM EQUATIONS HAVE CONVERGED

 AVERAGE MOMENT                     1.295E-05   TIME AVG. MOMENT      1.295E-05
 LARGEST SCALED RESIDUAL MOMENT    -9.810E-07   AT NODE          2   DOF  5
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT    -9.810E-07
 LARGEST INCREMENT OF ROTATION     -4.868E-05   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION     4.093E-12   AT NODE      33118   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.


 ***NOTE: THE SOLUTION APPEARS TO BE DIVERGING. CONVERGENCE IS JUDGED UNLIKELY.


  INCREMENT     1 STARTS. ATTEMPT NUMBER  3
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.6s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     1


 AVERAGE FORCE                      1.233E-03   TIME AVG. FORCE       1.233E-03
 LARGEST SCALED RESIDUAL FORCE     -1.146E-06   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE     -1.146E-06
 LARGEST INCREMENT OF DISP.        -2.297E-04   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -2.297E-04   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 ESTIMATE OF DISP.    CORRECTION   -3.369E-10
          FORCE     EQUILIB. ACCEPTED BASED ON SMALL RESIDUAL AND ESTIMATED CORRECTION

 AVERAGE MOMENT                     8.089E-07   TIME AVG. MOMENT      8.089E-07
 LARGEST SCALED RESIDUAL MOMENT     4.998E-07   AT NODE          2   DOF  5
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT     4.998E-07
 LARGEST INCREMENT OF ROTATION     -3.040E-06   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION    -3.040E-06   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.9s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     2


 AVERAGE FORCE                      1.233E-03   TIME AVG. FORCE       1.233E-03
 LARGEST SCALED RESIDUAL FORCE     -5.411E-08   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE     -5.411E-08
 LARGEST INCREMENT OF DISP.        -2.297E-04   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -2.389E-08   AT NODE       3744   DOF  3
   INSTANCE: SHELL-1                                                                         
          THE FORCE     EQUILIBRIUM EQUATIONS HAVE CONVERGED

 AVERAGE MOMENT                     8.090E-07   TIME AVG. MOMENT      8.090E-07
 LARGEST SCALED RESIDUAL MOMENT    -3.201E-07   AT NODE          2   DOF  6
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT    -3.201E-07
 LARGEST INCREMENT OF ROTATION     -3.041E-06   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION    -3.915E-09   AT NODE       3709   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.9s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     3


 AVERAGE FORCE                      1.233E-03   TIME AVG. FORCE       1.233E-03
 LARGEST SCALED RESIDUAL FORCE     -4.647E-08   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE     -4.647E-08
 LARGEST INCREMENT OF DISP.        -2.297E-04   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.        1.342E-11   AT NODE       2573   DOF  2
   INSTANCE: SHELL-1                                                                         
          THE FORCE     EQUILIBRIUM EQUATIONS HAVE CONVERGED

 AVERAGE MOMENT                     8.090E-07   TIME AVG. MOMENT      8.090E-07
 LARGEST SCALED RESIDUAL MOMENT     8.873E-07   AT NODE          2   DOF  5
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT     8.873E-07
 LARGEST INCREMENT OF ROTATION     -3.041E-06   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION     4.086E-12   AT NODE      49186   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.9s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     4


 AVERAGE FORCE                      1.233E-03   TIME AVG. FORCE       1.233E-03
 LARGEST SCALED RESIDUAL FORCE      6.266E-08   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE      6.266E-08
 LARGEST INCREMENT OF DISP.        -2.297E-04   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.        1.771E-11   AT NODE      13083   DOF  2
   INSTANCE: SHELL-1                                                                         
          THE FORCE     EQUILIBRIUM EQUATIONS HAVE CONVERGED

 AVERAGE MOMENT                     8.090E-07   TIME AVG. MOMENT      8.090E-07
 LARGEST SCALED RESIDUAL MOMENT    -7.285E-07   AT NODE          2   DOF  5
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT    -7.285E-07
 LARGEST INCREMENT OF ROTATION     -3.041E-06   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION    -3.878E-12   AT NODE      28945   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  2.0s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     5


 AVERAGE FORCE                      1.233E-03   TIME AVG. FORCE       1.233E-03
 LARGEST SCALED RESIDUAL FORCE      1.077E-07   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE      1.077E-07
 LARGEST INCREMENT OF DISP.        -2.297E-04   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.        1.463E-11   AT NODE       2579   DOF  2
   INSTANCE: SHELL-1                                                                         
          THE FORCE     EQUILIBRIUM EQUATIONS HAVE CONVERGED

 AVERAGE MOMENT                     8.090E-07   TIME AVG. MOMENT      8.090E-07
 LARGEST SCALED RESIDUAL MOMENT    -2.333E-07   AT NODE          2   DOF  5
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT    -2.333E-07
 LARGEST INCREMENT OF ROTATION     -3.041E-06   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION     3.583E-12   AT NODE      34203   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.7s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     6


 AVERAGE FORCE                      1.233E-03   TIME AVG. FORCE       1.233E-03
 LARGEST SCALED RESIDUAL FORCE     -1.142E-07   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE     -1.142E-07
 LARGEST INCREMENT OF DISP.        -2.297E-04   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -1.508E-11   AT NODE      33891   DOF  2
   INSTANCE: SHELL-1                                                                         
          THE FORCE     EQUILIBRIUM EQUATIONS HAVE CONVERGED

 AVERAGE MOMENT                     8.090E-07   TIME AVG. MOMENT      8.090E-07
 LARGEST SCALED RESIDUAL MOMENT    -5.243E-07   AT NODE          2   DOF  6
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT    -5.243E-07
 LARGEST INCREMENT OF ROTATION     -3.041E-06   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION     3.763E-12   AT NODE       7852   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.6s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     7


 AVERAGE FORCE                      1.233E-03   TIME AVG. FORCE       1.233E-03
 LARGEST SCALED RESIDUAL FORCE     -4.883E-08   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE     -4.883E-08
 LARGEST INCREMENT OF DISP.        -2.297E-04   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -2.122E-11   AT NODE       2634   DOF  2
   INSTANCE: SHELL-1                                                                         
          THE FORCE     EQUILIBRIUM EQUATIONS HAVE CONVERGED

 AVERAGE MOMENT                     8.090E-07   TIME AVG. MOMENT      8.090E-07
 LARGEST SCALED RESIDUAL MOMENT     9.078E-07   AT NODE          2   DOF  6
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT     9.078E-07
 LARGEST INCREMENT OF ROTATION     -3.041E-06   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION     4.406E-12   AT NODE      34060   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.


 ***NOTE: THE SOLUTION APPEARS TO BE DIVERGING. CONVERGENCE IS JUDGED UNLIKELY.


  INCREMENT     1 STARTS. ATTEMPT NUMBER  4
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.6s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     1


 AVERAGE FORCE                      1.926E-05   TIME AVG. FORCE       1.926E-05
 LARGEST SCALED RESIDUAL FORCE     -8.941E-09   AT NODE      52114   DOF  1
   INSTANCE: SHELL-1                                                                         
  CORRESPONDING RESIDUAL FORCE     -8.941E-09
 LARGEST INCREMENT OF DISP.        -3.590E-06   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -3.590E-06   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 ESTIMATE OF DISP.    CORRECTION   -2.629E-12
          FORCE     EQUILIB. ACCEPTED BASED ON SMALL RESIDUAL AND ESTIMATED CORRECTION

 AVERAGE MOMENT                     1.264E-08   TIME AVG. MOMENT      2.180E-02
                                                (FROM FORCE     FIELD)
 LARGEST SCALED RESIDUAL MOMENT     3.328E-07   AT NODE          2   DOF  5
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT     3.328E-07
 LARGEST INCREMENT OF ROTATION     -4.751E-08   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION    -4.751E-08   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
          THE MOMENT    IS ZERO EVERYWHERE BUT THE MOMENT    RESIDUAL OR
          THE ROTATION CORRECTION IS NON-ZERO
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.6s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     2


 AVERAGE FORCE                      1.926E-05   TIME AVG. FORCE       1.926E-05
 LARGEST SCALED RESIDUAL FORCE     -8.655E-08   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE     -8.655E-08
 LARGEST INCREMENT OF DISP.        -3.590E-06   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.        2.911E-11   AT NODE       1101   DOF  2
   INSTANCE: SHELL-1                                                                         
          THE FORCE     EQUILIBRIUM EQUATIONS HAVE CONVERGED

 AVERAGE MOMENT                     1.264E-08   TIME AVG. MOMENT      2.180E-02
                                                (FROM FORCE     FIELD)
 LARGEST SCALED RESIDUAL MOMENT     1.126E-06   AT NODE          2   DOF  6
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT     1.126E-06
 LARGEST INCREMENT OF ROTATION     -4.751E-08   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION    -3.909E-12   AT NODE      25590   DOF  4
   INSTANCE: SHELL-1                                                                         
          ALL ROTATION CORRECTIONS ARE ZERO

 ITERATION SUMMARY FOR THE INCREMENT:   2 TOTAL ITERATIONS, OF WHICH
   0 ARE SEVERE DISCONTINUITY ITERATIONS AND  2 ARE EQUILIBRIUM ITERATIONS.


                                INCREMENT     1 SUMMARY


     CURRENT LOAD PROPORTIONALITY FACTOR         2.4414E-05
     TOTAL ARC LENGTH   1.563E-03, INCREMENT OF ARC LENGTH   1.563E-03


  INCREMENT     2 STARTS. ATTEMPT NUMBER  1
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.7s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     1


 AVERAGE FORCE                      3.896E-05   TIME AVG. FORCE       2.911E-05
 LARGEST SCALED RESIDUAL FORCE      1.056E-08   AT NODE      52524   DOF  1
   INSTANCE: SHELL-1                                                                         
  CORRESPONDING RESIDUAL FORCE      1.056E-08
 LARGEST INCREMENT OF DISP.        -3.590E-06   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -3.590E-06   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 ESTIMATE OF DISP.    CORRECTION    3.137E-12
          FORCE     EQUILIB. ACCEPTED BASED ON SMALL RESIDUAL AND ESTIMATED CORRECTION

 AVERAGE MOMENT                     2.528E-08   TIME AVG. MOMENT      1.000E-02
 LARGEST SCALED RESIDUAL MOMENT     6.377E-07   AT NODE          2   DOF  6
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT     6.377E-07
 LARGEST INCREMENT OF ROTATION     -4.751E-08   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION    -4.751E-08   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
          THE MOMENT    IS ZERO EVERYWHERE BUT THE MOMENT    RESIDUAL OR
          THE ROTATION CORRECTION IS NON-ZERO
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.6s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     2


 AVERAGE FORCE                      3.896E-05   TIME AVG. FORCE       2.911E-05
 LARGEST SCALED RESIDUAL FORCE     -1.005E-08   AT NODE        891   DOF  1
   INSTANCE: SHELL-1                                                                         
  CORRESPONDING RESIDUAL FORCE     -1.005E-08
 LARGEST INCREMENT OF DISP.        -3.590E-06   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -1.873E-11   AT NODE      10826   DOF  2
   INSTANCE: SHELL-1                                                                         
          THE FORCE     EQUILIBRIUM EQUATIONS HAVE CONVERGED

 AVERAGE MOMENT                     2.528E-08   TIME AVG. MOMENT      1.000E-02
 LARGEST SCALED RESIDUAL MOMENT    -5.184E-07   AT NODE          2   DOF  6
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT    -5.184E-07
 LARGEST INCREMENT OF ROTATION     -4.751E-08   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION     4.160E-12   AT NODE      25179   DOF  4
   INSTANCE: SHELL-1                                                                         
          ALL ROTATION CORRECTIONS ARE ZERO
          ARC LENGTH INCREMENT MAY NOW INCREASE TO    2.344E-03

 ITERATION SUMMARY FOR THE INCREMENT:   2 TOTAL ITERATIONS, OF WHICH
   0 ARE SEVERE DISCONTINUITY ITERATIONS AND  2 ARE EQUILIBRIUM ITERATIONS.


                                INCREMENT     2 SUMMARY


     CURRENT LOAD PROPORTIONALITY FACTOR         4.8828E-05
     TOTAL ARC LENGTH   3.125E-03, INCREMENT OF ARC LENGTH   1.563E-03


  INCREMENT     3 STARTS. ATTEMPT NUMBER  1
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.6s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     1


 AVERAGE FORCE                      6.818E-05   TIME AVG. FORCE       4.213E-05
 LARGEST SCALED RESIDUAL FORCE      2.212E-08   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE      2.212E-08
 LARGEST INCREMENT OF DISP.        -5.385E-06   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -5.385E-06   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 ESTIMATE OF DISP.    CORRECTION    6.571E-12
          FORCE     EQUILIB. ACCEPTED BASED ON SMALL RESIDUAL AND ESTIMATED CORRECTION

 AVERAGE MOMENT                     4.424E-08   TIME AVG. MOMENT      1.000E-02
 LARGEST SCALED RESIDUAL MOMENT    -8.675E-07   AT NODE          2   DOF  6
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT    -8.675E-07
 LARGEST INCREMENT OF ROTATION     -7.126E-08   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION    -7.126E-08   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
          THE MOMENT    IS ZERO EVERYWHERE BUT THE MOMENT    RESIDUAL OR
          THE ROTATION CORRECTION IS NON-ZERO
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.6s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     2


 AVERAGE FORCE                      6.818E-05   TIME AVG. FORCE       4.213E-05
 LARGEST SCALED RESIDUAL FORCE      8.609E-08   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE      8.609E-08
 LARGEST INCREMENT OF DISP.        -5.385E-06   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.        2.355E-11   AT NODE       2595   DOF  2
   INSTANCE: SHELL-1                                                                         
          THE FORCE     EQUILIBRIUM EQUATIONS HAVE CONVERGED

 AVERAGE MOMENT                     4.424E-08   TIME AVG. MOMENT      1.000E-02
 LARGEST SCALED RESIDUAL MOMENT     4.648E-07   AT NODE          2   DOF  6
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT     4.648E-07
 LARGEST INCREMENT OF ROTATION     -7.126E-08   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION    -4.644E-12   AT NODE      36843   DOF  4
   INSTANCE: SHELL-1                                                                         
          ALL ROTATION CORRECTIONS ARE ZERO
          ARC LENGTH INCREMENT MAY NOW INCREASE TO    3.516E-03

 ITERATION SUMMARY FOR THE INCREMENT:   2 TOTAL ITERATIONS, OF WHICH
   0 ARE SEVERE DISCONTINUITY ITERATIONS AND  2 ARE EQUILIBRIUM ITERATIONS.


                                INCREMENT     3 SUMMARY


     CURRENT LOAD PROPORTIONALITY FACTOR         8.5449E-05
     TOTAL ARC LENGTH   5.469E-03, INCREMENT OF ARC LENGTH   2.344E-03


  INCREMENT     4 STARTS. ATTEMPT NUMBER  1
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.9s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     1


 AVERAGE FORCE                      1.120E-04   TIME AVG. FORCE       5.960E-05
 LARGEST SCALED RESIDUAL FORCE     -2.269E-08   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE     -2.269E-08
 LARGEST INCREMENT OF DISP.        -8.077E-06   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -8.077E-06   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 ESTIMATE OF DISP.    CORRECTION   -6.739E-12
          FORCE     EQUILIB. ACCEPTED BASED ON SMALL RESIDUAL AND ESTIMATED CORRECTION

 AVERAGE MOMENT                     7.268E-08   TIME AVG. MOMENT      1.000E-02
 LARGEST SCALED RESIDUAL MOMENT     5.575E-07   AT NODE          2   DOF  6
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT     5.575E-07
 LARGEST INCREMENT OF ROTATION     -1.069E-07   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION    -1.069E-07   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
          THE MOMENT    IS ZERO EVERYWHERE BUT THE MOMENT    RESIDUAL OR
          THE ROTATION CORRECTION IS NON-ZERO
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  2.0s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     2


 AVERAGE FORCE                      1.120E-04   TIME AVG. FORCE       5.960E-05
 LARGEST SCALED RESIDUAL FORCE      9.011E-08   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE      9.011E-08
 LARGEST INCREMENT OF DISP.        -8.077E-06   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -3.965E-11   AT NODE       3744   DOF  3
   INSTANCE: SHELL-1                                                                         
          THE FORCE     EQUILIBRIUM EQUATIONS HAVE CONVERGED

 AVERAGE MOMENT                     7.268E-08   TIME AVG. MOMENT      1.000E-02
 LARGEST SCALED RESIDUAL MOMENT    -9.266E-07   AT NODE          2   DOF  6
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT    -9.266E-07
 LARGEST INCREMENT OF ROTATION     -1.069E-07   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION    -5.982E-12   AT NODE       3744   DOF  4
   INSTANCE: SHELL-1                                                                         
          ALL ROTATION CORRECTIONS ARE ZERO
          ARC LENGTH INCREMENT MAY NOW INCREASE TO    5.273E-03

 ITERATION SUMMARY FOR THE INCREMENT:   2 TOTAL ITERATIONS, OF WHICH
   0 ARE SEVERE DISCONTINUITY ITERATIONS AND  2 ARE EQUILIBRIUM ITERATIONS.


                                INCREMENT     4 SUMMARY


     CURRENT LOAD PROPORTIONALITY FACTOR         1.4038E-04
     TOTAL ARC LENGTH   8.984E-03, INCREMENT OF ARC LENGTH   3.516E-03


  INCREMENT     5 STARTS. ATTEMPT NUMBER  1
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  2.0s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     1


 AVERAGE FORCE                      1.777E-04   TIME AVG. FORCE       8.323E-05
 LARGEST SCALED RESIDUAL FORCE     -1.078E-08   AT NODE      52589   DOF  1
   INSTANCE: SHELL-1                                                                         
  CORRESPONDING RESIDUAL FORCE     -1.078E-08
 LARGEST INCREMENT OF DISP.        -1.212E-05   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -1.212E-05   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 ESTIMATE OF DISP.    CORRECTION   -3.202E-12
          FORCE     EQUILIB. ACCEPTED BASED ON SMALL RESIDUAL AND ESTIMATED CORRECTION

 AVERAGE MOMENT                     1.153E-07   TIME AVG. MOMENT      1.153E-07
 LARGEST SCALED RESIDUAL MOMENT    -5.689E-07   AT NODE          2   DOF  5
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT    -5.689E-07
 LARGEST INCREMENT OF ROTATION     -1.603E-07   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION    -1.603E-07   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.7s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     2


 AVERAGE FORCE                      1.777E-04   TIME AVG. FORCE       8.323E-05
 LARGEST SCALED RESIDUAL FORCE      1.025E-07   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE      1.025E-07
 LARGEST INCREMENT OF DISP.        -1.212E-05   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -6.338E-11   AT NODE       3638   DOF  3
   INSTANCE: SHELL-1                                                                         
          THE FORCE     EQUILIBRIUM EQUATIONS HAVE CONVERGED

 AVERAGE MOMENT                     1.153E-07   TIME AVG. MOMENT      1.153E-07
 LARGEST SCALED RESIDUAL MOMENT    -6.198E-07   AT NODE          2   DOF  6
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT    -6.198E-07
 LARGEST INCREMENT OF ROTATION     -1.603E-07   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION     1.084E-11   AT NODE       3727   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.6s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     3


 AVERAGE FORCE                      1.777E-04   TIME AVG. FORCE       8.323E-05
 LARGEST SCALED RESIDUAL FORCE     -1.828E-07   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE     -1.828E-07
 LARGEST INCREMENT OF DISP.        -1.212E-05   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -1.285E-11   AT NODE       1140   DOF  2
   INSTANCE: SHELL-1                                                                         
          THE FORCE     EQUILIBRIUM EQUATIONS HAVE CONVERGED

 AVERAGE MOMENT                     1.153E-07   TIME AVG. MOMENT      1.153E-07
 LARGEST SCALED RESIDUAL MOMENT     6.492E-07   AT NODE          2   DOF  6
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT     6.492E-07
 LARGEST INCREMENT OF ROTATION     -1.603E-07   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION    -3.869E-12   AT NODE      13926   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.7s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     4


 AVERAGE FORCE                      1.777E-04   TIME AVG. FORCE       8.323E-05
 LARGEST SCALED RESIDUAL FORCE      1.483E-07   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE      1.483E-07
 LARGEST INCREMENT OF DISP.        -1.212E-05   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -1.313E-11   AT NODE      14453   DOF  2
   INSTANCE: SHELL-1                                                                         
          THE FORCE     EQUILIBRIUM EQUATIONS HAVE CONVERGED

 AVERAGE MOMENT                     1.153E-07   TIME AVG. MOMENT      1.153E-07
 LARGEST SCALED RESIDUAL MOMENT    -2.722E-07   AT NODE          2   DOF  5
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT    -2.722E-07
 LARGEST INCREMENT OF ROTATION     -1.603E-07   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION    -3.928E-12   AT NODE       4856   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.6s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     5


 AVERAGE FORCE                      1.777E-04   TIME AVG. FORCE       8.323E-05
 LARGEST SCALED RESIDUAL FORCE     -1.150E-07   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE     -1.150E-07
 LARGEST INCREMENT OF DISP.        -1.212E-05   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.        1.483E-11   AT NODE       2642   DOF  2
   INSTANCE: SHELL-1                                                                         
          THE FORCE     EQUILIBRIUM EQUATIONS HAVE CONVERGED

 AVERAGE MOMENT                     1.153E-07   TIME AVG. MOMENT      1.153E-07
 LARGEST SCALED RESIDUAL MOMENT    -1.252E-07   AT NODE          2   DOF  6
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT    -1.252E-07
 LARGEST INCREMENT OF ROTATION     -1.603E-07   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION     3.743E-12   AT NODE       4871   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.6s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     6


 AVERAGE FORCE                      1.777E-04   TIME AVG. FORCE       8.323E-05
 LARGEST SCALED RESIDUAL FORCE     -2.139E-08   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE     -2.139E-08
 LARGEST INCREMENT OF DISP.        -1.212E-05   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.        2.260E-11   AT NODE       3676   DOF  3
   INSTANCE: SHELL-1                                                                         
          THE FORCE     EQUILIBRIUM EQUATIONS HAVE CONVERGED

 AVERAGE MOMENT                     1.153E-07   TIME AVG. MOMENT      1.153E-07
 LARGEST SCALED RESIDUAL MOMENT     5.459E-07   AT NODE          2   DOF  5
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT     5.459E-07
 LARGEST INCREMENT OF ROTATION     -1.603E-07   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION     3.273E-12   AT NODE      10891   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.


 ***NOTE: THE SOLUTION APPEARS TO BE DIVERGING. CONVERGENCE IS JUDGED UNLIKELY.


  INCREMENT     5 STARTS. ATTEMPT NUMBER  2
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.8s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     1


 AVERAGE FORCE                      1.367E-04   TIME AVG. FORCE       7.501E-05
 LARGEST SCALED RESIDUAL FORCE      9.569E-09   AT NODE      52590   DOF  1
   INSTANCE: SHELL-1                                                                         
  CORRESPONDING RESIDUAL FORCE      9.569E-09
 LARGEST INCREMENT OF DISP.        -4.543E-06   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -4.543E-06   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 ESTIMATE OF DISP.    CORRECTION    2.833E-12
          FORCE     EQUILIB. ACCEPTED BASED ON SMALL RESIDUAL AND ESTIMATED CORRECTION

 AVERAGE MOMENT                     8.868E-08   TIME AVG. MOMENT      1.000E-02
 LARGEST SCALED RESIDUAL MOMENT    -5.876E-07   AT NODE          2   DOF  5
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT    -5.876E-07
 LARGEST INCREMENT OF ROTATION     -6.013E-08   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION    -6.013E-08   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
          THE MOMENT    IS ZERO EVERYWHERE BUT THE MOMENT    RESIDUAL OR
          THE ROTATION CORRECTION IS NON-ZERO
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  2.0s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     2


 AVERAGE FORCE                      1.367E-04   TIME AVG. FORCE       7.501E-05
 LARGEST SCALED RESIDUAL FORCE     -2.047E-08   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE     -2.047E-08
 LARGEST INCREMENT OF DISP.        -4.543E-06   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -1.799E-11   AT NODE        206   DOF  2
   INSTANCE: SHELL-1                                                                         
          THE FORCE     EQUILIBRIUM EQUATIONS HAVE CONVERGED

 AVERAGE MOMENT                     8.868E-08   TIME AVG. MOMENT      1.000E-02
 LARGEST SCALED RESIDUAL MOMENT     8.621E-07   AT NODE          2   DOF  5
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT     8.621E-07
 LARGEST INCREMENT OF ROTATION     -6.013E-08   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION     4.102E-12   AT NODE      12486   DOF  4
   INSTANCE: SHELL-1                                                                         
          ALL ROTATION CORRECTIONS ARE ZERO
          ARC LENGTH INCREMENT MAY NOW INCREASE TO    1.978E-03

 ITERATION SUMMARY FOR THE INCREMENT:   2 TOTAL ITERATIONS, OF WHICH
   0 ARE SEVERE DISCONTINUITY ITERATIONS AND  2 ARE EQUILIBRIUM ITERATIONS.


                                INCREMENT     5 SUMMARY


     CURRENT LOAD PROPORTIONALITY FACTOR         1.7128E-04
     TOTAL ARC LENGTH   1.030E-02, INCREMENT OF ARC LENGTH   1.318E-03


  INCREMENT     6 STARTS. ATTEMPT NUMBER  1
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.9s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     1


 AVERAGE FORCE                      1.736E-04   TIME AVG. FORCE       9.145E-05
 LARGEST SCALED RESIDUAL FORCE      1.003E-08   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE      1.003E-08
 LARGEST INCREMENT OF DISP.        -6.815E-06   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -6.815E-06   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 ESTIMATE OF DISP.    CORRECTION    2.978E-12
          FORCE     EQUILIB. ACCEPTED BASED ON SMALL RESIDUAL AND ESTIMATED CORRECTION

 AVERAGE MOMENT                     1.127E-07   TIME AVG. MOMENT      1.127E-07
 LARGEST SCALED RESIDUAL MOMENT     1.871E-07   AT NODE          2   DOF  5
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT     1.871E-07
 LARGEST INCREMENT OF ROTATION     -9.019E-08   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION    -9.019E-08   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.7s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     2


 AVERAGE FORCE                      1.736E-04   TIME AVG. FORCE       9.145E-05
 LARGEST SCALED RESIDUAL FORCE      2.897E-08   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE      2.897E-08
 LARGEST INCREMENT OF DISP.        -6.815E-06   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.        3.180E-11   AT NODE       3762   DOF  3
   INSTANCE: SHELL-1                                                                         
          THE FORCE     EQUILIBRIUM EQUATIONS HAVE CONVERGED

 AVERAGE MOMENT                     1.127E-07   TIME AVG. MOMENT      1.127E-07
 LARGEST SCALED RESIDUAL MOMENT    -1.954E-08   AT NODE          2   DOF  5
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT    -1.954E-08
 LARGEST INCREMENT OF ROTATION     -9.019E-08   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION     4.589E-12   AT NODE      52546   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.6s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     3


 AVERAGE FORCE                      1.736E-04   TIME AVG. FORCE       9.145E-05
 LARGEST SCALED RESIDUAL FORCE     -1.025E-07   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE     -1.025E-07
 LARGEST INCREMENT OF DISP.        -6.815E-06   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -1.715E-11   AT NODE      13491   DOF  2
   INSTANCE: SHELL-1                                                                         
          THE FORCE     EQUILIBRIUM EQUATIONS HAVE CONVERGED

 AVERAGE MOMENT                     1.127E-07   TIME AVG. MOMENT      1.127E-07
 LARGEST SCALED RESIDUAL MOMENT     2.696E-07   AT NODE          2   DOF  5
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT     2.696E-07
 LARGEST INCREMENT OF ROTATION     -9.019E-08   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION     3.518E-12   AT NODE      32229   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.6s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     4


 AVERAGE FORCE                      1.736E-04   TIME AVG. FORCE       9.145E-05
 LARGEST SCALED RESIDUAL FORCE      1.113E-07   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE      1.113E-07
 LARGEST INCREMENT OF DISP.        -6.815E-06   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.        1.425E-11   AT NODE       2004   DOF  2
   INSTANCE: SHELL-1                                                                         
          THE FORCE     EQUILIBRIUM EQUATIONS HAVE CONVERGED

 AVERAGE MOMENT                     1.127E-07   TIME AVG. MOMENT      1.127E-07
 LARGEST SCALED RESIDUAL MOMENT    -5.219E-07   AT NODE          2   DOF  5
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT    -5.219E-07
 LARGEST INCREMENT OF ROTATION     -9.019E-08   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION     3.603E-12   AT NODE      49703   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.


 ***NOTE: THE SOLUTION APPEARS TO BE DIVERGING. CONVERGENCE IS JUDGED UNLIKELY.


  INCREMENT     6 STARTS. ATTEMPT NUMBER  2
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.6s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     1


 AVERAGE FORCE                      1.505E-04   TIME AVG. FORCE       8.760E-05
 LARGEST SCALED RESIDUAL FORCE      9.857E-09   AT NODE      52017   DOF  1
   INSTANCE: SHELL-1                                                                         
  CORRESPONDING RESIDUAL FORCE      9.857E-09
 LARGEST INCREMENT OF DISP.        -2.556E-06   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -2.556E-06   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 ESTIMATE OF DISP.    CORRECTION    2.918E-12
          FORCE     EQUILIB. ACCEPTED BASED ON SMALL RESIDUAL AND ESTIMATED CORRECTION

 AVERAGE MOMENT                     9.767E-08   TIME AVG. MOMENT      1.000E-02
 LARGEST SCALED RESIDUAL MOMENT     8.544E-07   AT NODE          2   DOF  5
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT     8.544E-07
 LARGEST INCREMENT OF ROTATION     -3.382E-08   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION    -3.382E-08   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
          THE MOMENT    IS ZERO EVERYWHERE BUT THE MOMENT    RESIDUAL OR
          THE ROTATION CORRECTION IS NON-ZERO
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.7s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     2


 AVERAGE FORCE                      1.505E-04   TIME AVG. FORCE       8.760E-05
 LARGEST SCALED RESIDUAL FORCE     -4.178E-08   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE     -4.178E-08
 LARGEST INCREMENT OF DISP.        -2.556E-06   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -1.772E-11   AT NODE      39181   DOF  2
   INSTANCE: SHELL-1                                                                         
          THE FORCE     EQUILIBRIUM EQUATIONS HAVE CONVERGED

 AVERAGE MOMENT                     9.767E-08   TIME AVG. MOMENT      1.000E-02
 LARGEST SCALED RESIDUAL MOMENT    -6.075E-07   AT NODE          2   DOF  5
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT    -6.075E-07
 LARGEST INCREMENT OF ROTATION     -3.382E-08   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION     4.162E-12   AT NODE       9241   DOF  4
   INSTANCE: SHELL-1                                                                         
          ALL ROTATION CORRECTIONS ARE ZERO
          ARC LENGTH INCREMENT MAY NOW INCREASE TO    7.416E-04

 ITERATION SUMMARY FOR THE INCREMENT:   2 TOTAL ITERATIONS, OF WHICH
   0 ARE SEVERE DISCONTINUITY ITERATIONS AND  2 ARE EQUILIBRIUM ITERATIONS.


                                INCREMENT     6 SUMMARY


     CURRENT LOAD PROPORTIONALITY FACTOR         1.8866E-04
     TOTAL ARC LENGTH   1.080E-02, INCREMENT OF ARC LENGTH   4.944E-04


  INCREMENT     7 STARTS. ATTEMPT NUMBER  1
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.9s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     1


 AVERAGE FORCE                      1.713E-04   TIME AVG. FORCE       9.956E-05
 LARGEST SCALED RESIDUAL FORCE      2.186E-08   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE      2.186E-08
 LARGEST INCREMENT OF DISP.        -3.833E-06   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -3.833E-06   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 ESTIMATE OF DISP.    CORRECTION    6.493E-12
          FORCE     EQUILIB. ACCEPTED BASED ON SMALL RESIDUAL AND ESTIMATED CORRECTION

 AVERAGE MOMENT                     1.112E-07   TIME AVG. MOMENT      1.112E-07
 LARGEST SCALED RESIDUAL MOMENT    -2.232E-07   AT NODE          2   DOF  5
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT    -2.232E-07
 LARGEST INCREMENT OF ROTATION     -5.073E-08   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION    -5.073E-08   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.9s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     2


 AVERAGE FORCE                      1.713E-04   TIME AVG. FORCE       9.956E-05
 LARGEST SCALED RESIDUAL FORCE     -6.795E-08   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE     -6.795E-08
 LARGEST INCREMENT OF DISP.        -3.833E-06   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -1.587E-11   AT NODE      10345   DOF  2
   INSTANCE: SHELL-1                                                                         
          THE FORCE     EQUILIBRIUM EQUATIONS HAVE CONVERGED

 AVERAGE MOMENT                     1.112E-07   TIME AVG. MOMENT      1.112E-07
 LARGEST SCALED RESIDUAL MOMENT    -5.957E-07   AT NODE          2   DOF  6
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT    -5.957E-07
 LARGEST INCREMENT OF ROTATION     -5.073E-08   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION     4.671E-12   AT NODE       4421   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  2.0s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     3


 AVERAGE FORCE                      1.713E-04   TIME AVG. FORCE       9.956E-05
 LARGEST SCALED RESIDUAL FORCE     -1.050E-08   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE     -1.050E-08
 LARGEST INCREMENT OF DISP.        -3.833E-06   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.        1.794E-11   AT NODE       2109   DOF  2
   INSTANCE: SHELL-1                                                                         
          THE FORCE     EQUILIBRIUM EQUATIONS HAVE CONVERGED

 AVERAGE MOMENT                     1.112E-07   TIME AVG. MOMENT      1.112E-07
 LARGEST SCALED RESIDUAL MOMENT     8.410E-07   AT NODE          2   DOF  6
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT     8.410E-07
 LARGEST INCREMENT OF ROTATION     -5.073E-08   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION     3.585E-12   AT NODE      29026   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.7s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     4


 AVERAGE FORCE                      1.713E-04   TIME AVG. FORCE       9.956E-05
 LARGEST SCALED RESIDUAL FORCE      8.959E-09   AT NODE      52630   DOF  1
   INSTANCE: SHELL-1                                                                         
  CORRESPONDING RESIDUAL FORCE      8.959E-09
 LARGEST INCREMENT OF DISP.        -3.833E-06   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -1.354E-11   AT NODE       1085   DOF  2
   INSTANCE: SHELL-1                                                                         
          THE FORCE     EQUILIBRIUM EQUATIONS HAVE CONVERGED

 AVERAGE MOMENT                     1.112E-07   TIME AVG. MOMENT      1.112E-07
 LARGEST SCALED RESIDUAL MOMENT     2.568E-07   AT NODE          2   DOF  6
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT     2.568E-07
 LARGEST INCREMENT OF ROTATION     -5.073E-08   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION    -3.583E-12   AT NODE      37909   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.6s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     5


 AVERAGE FORCE                      1.713E-04   TIME AVG. FORCE       9.956E-05
 LARGEST SCALED RESIDUAL FORCE      1.332E-07   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE      1.332E-07
 LARGEST INCREMENT OF DISP.        -3.833E-06   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.        1.944E-11   AT NODE      37257   DOF  2
   INSTANCE: SHELL-1                                                                         
          THE FORCE     EQUILIBRIUM EQUATIONS HAVE CONVERGED

 AVERAGE MOMENT                     1.112E-07   TIME AVG. MOMENT      1.112E-07
 LARGEST SCALED RESIDUAL MOMENT    -5.118E-07   AT NODE          2   DOF  6
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT    -5.118E-07
 LARGEST INCREMENT OF ROTATION     -5.073E-08   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION    -3.216E-12   AT NODE      29365   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.6s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     6


 AVERAGE FORCE                      1.713E-04   TIME AVG. FORCE       9.956E-05
 LARGEST SCALED RESIDUAL FORCE     -8.710E-08   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE     -8.710E-08
 LARGEST INCREMENT OF DISP.        -3.833E-06   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -1.821E-11   AT NODE      13526   DOF  2
   INSTANCE: SHELL-1                                                                         
          THE FORCE     EQUILIBRIUM EQUATIONS HAVE CONVERGED

 AVERAGE MOMENT                     1.112E-07   TIME AVG. MOMENT      1.112E-07
 LARGEST SCALED RESIDUAL MOMENT     1.109E-08   AT NODE          2   DOF  5
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT     1.109E-08
 LARGEST INCREMENT OF ROTATION     -5.073E-08   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION    -3.912E-12   AT NODE       9562   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.6s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     7


 AVERAGE FORCE                      1.713E-04   TIME AVG. FORCE       9.956E-05
 LARGEST SCALED RESIDUAL FORCE      6.095E-08   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE      6.095E-08
 LARGEST INCREMENT OF DISP.        -3.833E-06   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -1.771E-11   AT NODE      11937   DOF  2
   INSTANCE: SHELL-1                                                                         
          THE FORCE     EQUILIBRIUM EQUATIONS HAVE CONVERGED

 AVERAGE MOMENT                     1.112E-07   TIME AVG. MOMENT      1.112E-07
 LARGEST SCALED RESIDUAL MOMENT     5.450E-07   AT NODE          2   DOF  5
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT     5.450E-07
 LARGEST INCREMENT OF ROTATION     -5.073E-08   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION    -3.979E-12   AT NODE      35575   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.


 ***NOTE: THE SOLUTION APPEARS TO BE DIVERGING. CONVERGENCE IS JUDGED UNLIKELY.


  INCREMENT     7 STARTS. ATTEMPT NUMBER  2
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.6s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     1


 AVERAGE FORCE                      1.583E-04   TIME AVG. FORCE       9.771E-05
 LARGEST SCALED RESIDUAL FORCE      2.842E-08   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE      2.842E-08
 LARGEST INCREMENT OF DISP.        -1.438E-06   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -1.438E-06   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 ESTIMATE OF DISP.    CORRECTION    8.413E-12
          FORCE     EQUILIB. ACCEPTED BASED ON SMALL RESIDUAL AND ESTIMATED CORRECTION

 AVERAGE MOMENT                     1.027E-07   TIME AVG. MOMENT      1.027E-07
 LARGEST SCALED RESIDUAL MOMENT    -6.946E-07   AT NODE          2   DOF  5
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT    -6.946E-07
 LARGEST INCREMENT OF ROTATION     -1.902E-08   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION    -1.902E-08   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.9s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     2


 AVERAGE FORCE                      1.583E-04   TIME AVG. FORCE       9.771E-05
 LARGEST SCALED RESIDUAL FORCE     -3.552E-08   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE     -3.552E-08
 LARGEST INCREMENT OF DISP.        -1.438E-06   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.        2.406E-11   AT NODE      37960   DOF  2
   INSTANCE: SHELL-1                                                                         
          THE FORCE     EQUILIBRIUM EQUATIONS HAVE CONVERGED

 AVERAGE MOMENT                     1.027E-07   TIME AVG. MOMENT      1.027E-07
 LARGEST SCALED RESIDUAL MOMENT     4.783E-07   AT NODE          2   DOF  5
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT     4.783E-07
 LARGEST INCREMENT OF ROTATION     -1.903E-08   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION    -4.137E-12   AT NODE      34529   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  2.0s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     3


 AVERAGE FORCE                      1.583E-04   TIME AVG. FORCE       9.771E-05
 LARGEST SCALED RESIDUAL FORCE     -8.013E-08   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE     -8.013E-08
 LARGEST INCREMENT OF DISP.        -1.438E-06   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.        1.588E-11   AT NODE       2619   DOF  2
   INSTANCE: SHELL-1                                                                         
          THE FORCE     EQUILIBRIUM EQUATIONS HAVE CONVERGED

 AVERAGE MOMENT                     1.027E-07   TIME AVG. MOMENT      1.027E-07
 LARGEST SCALED RESIDUAL MOMENT     5.699E-07   AT NODE          2   DOF  5
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT     5.699E-07
 LARGEST INCREMENT OF ROTATION     -1.903E-08   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION    -3.802E-12   AT NODE      29013   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.9s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     4


 AVERAGE FORCE                      1.583E-04   TIME AVG. FORCE       9.771E-05
 LARGEST SCALED RESIDUAL FORCE      6.332E-08   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE      6.332E-08
 LARGEST INCREMENT OF DISP.        -1.438E-06   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -1.462E-11   AT NODE       2610   DOF  2
   INSTANCE: SHELL-1                                                                         
          THE FORCE     EQUILIBRIUM EQUATIONS HAVE CONVERGED

 AVERAGE MOMENT                     1.027E-07   TIME AVG. MOMENT      1.027E-07
 LARGEST SCALED RESIDUAL MOMENT    -9.575E-07   AT NODE          2   DOF  5
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT    -9.575E-07
 LARGEST INCREMENT OF ROTATION     -1.903E-08   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION     4.298E-12   AT NODE      28243   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.


 ***NOTE: THE SOLUTION APPEARS TO BE DIVERGING. CONVERGENCE IS JUDGED UNLIKELY.


  INCREMENT     7 STARTS. ATTEMPT NUMBER  3
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.8s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     1


 AVERAGE FORCE                      1.513E-04   TIME AVG. FORCE       9.670E-05
 LARGEST SCALED RESIDUAL FORCE      1.989E-08   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE      1.989E-08
 LARGEST INCREMENT OF DISP.        -1.348E-07   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -1.348E-07   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 ESTIMATE OF DISP.    CORRECTION    5.849E-12
          FORCE     EQUILIB. ACCEPTED BASED ON SMALL RESIDUAL AND ESTIMATED CORRECTION

 AVERAGE MOMENT                     9.815E-08   TIME AVG. MOMENT      1.000E-02
 LARGEST SCALED RESIDUAL MOMENT    -2.947E-07   AT NODE          2   DOF  6
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT    -2.947E-07
 LARGEST INCREMENT OF ROTATION     -1.784E-09   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION    -1.784E-09   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
          ALL ROTATION CORRECTIONS ARE ZERO
          ARC LENGTH INCREMENT MAY NOW INCREASE TO    6.952E-05

 ITERATION SUMMARY FOR THE INCREMENT:   1 TOTAL ITERATIONS, OF WHICH
   0 ARE SEVERE DISCONTINUITY ITERATIONS AND  1 ARE EQUILIBRIUM ITERATIONS.


                                INCREMENT     7 SUMMARY


     CURRENT LOAD PROPORTIONALITY FACTOR         1.8958E-04
     TOTAL ARC LENGTH   1.084E-02, INCREMENT OF ARC LENGTH   4.635E-05


  INCREMENT     8 STARTS. ATTEMPT NUMBER  1
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.6s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     1


 AVERAGE FORCE                      1.524E-04   TIME AVG. FORCE       1.037E-04
 LARGEST SCALED RESIDUAL FORCE      1.093E-08   AT NODE      52481   DOF  1
   INSTANCE: SHELL-1                                                                         
  CORRESPONDING RESIDUAL FORCE      1.093E-08
 LARGEST INCREMENT OF DISP.        -2.021E-07   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -2.021E-07   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 ESTIMATE OF DISP.    CORRECTION    3.245E-12
          FORCE     EQUILIB. ACCEPTED BASED ON SMALL RESIDUAL AND ESTIMATED CORRECTION

 AVERAGE MOMENT                     9.886E-08   TIME AVG. MOMENT      1.000E-02
 LARGEST SCALED RESIDUAL MOMENT     3.670E-07   AT NODE          2   DOF  6
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT     3.670E-07
 LARGEST INCREMENT OF ROTATION     -2.675E-09   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION    -2.675E-09   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
          ALL ROTATION CORRECTIONS ARE ZERO
          ARC LENGTH INCREMENT MAY NOW INCREASE TO    1.043E-04

 ITERATION SUMMARY FOR THE INCREMENT:   1 TOTAL ITERATIONS, OF WHICH
   0 ARE SEVERE DISCONTINUITY ITERATIONS AND  1 ARE EQUILIBRIUM ITERATIONS.


                                INCREMENT     8 SUMMARY


     CURRENT LOAD PROPORTIONALITY FACTOR         1.9095E-04
     TOTAL ARC LENGTH   1.091E-02, INCREMENT OF ARC LENGTH   6.952E-05


  INCREMENT     9 STARTS. ATTEMPT NUMBER  1
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.6s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     1


 AVERAGE FORCE                      1.540E-04   TIME AVG. FORCE       1.093E-04
 LARGEST SCALED RESIDUAL FORCE      3.274E-08   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE      3.274E-08
 LARGEST INCREMENT OF DISP.        -3.032E-07   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -3.032E-07   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 ESTIMATE OF DISP.    CORRECTION    9.724E-12
          FORCE     EQUILIB. ACCEPTED BASED ON SMALL RESIDUAL AND ESTIMATED CORRECTION

 AVERAGE MOMENT                     9.993E-08   TIME AVG. MOMENT      1.000E-02
 LARGEST SCALED RESIDUAL MOMENT     1.239E-07   AT NODE          2   DOF  6
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT     1.239E-07
 LARGEST INCREMENT OF ROTATION     -4.013E-09   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION    -4.013E-09   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
          ALL ROTATION CORRECTIONS ARE ZERO
          ARC LENGTH INCREMENT MAY NOW INCREASE TO    1.564E-04

 ITERATION SUMMARY FOR THE INCREMENT:   1 TOTAL ITERATIONS, OF WHICH
   0 ARE SEVERE DISCONTINUITY ITERATIONS AND  1 ARE EQUILIBRIUM ITERATIONS.


                                INCREMENT     9 SUMMARY


     CURRENT LOAD PROPORTIONALITY FACTOR         1.9301E-04
     TOTAL ARC LENGTH   1.102E-02, INCREMENT OF ARC LENGTH   1.043E-04


  INCREMENT    10 STARTS. ATTEMPT NUMBER  1
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.8s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     1


 AVERAGE FORCE                      1.565E-04   TIME AVG. FORCE       1.140E-04
 LARGEST SCALED RESIDUAL FORCE      2.588E-08   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE      2.588E-08
 LARGEST INCREMENT OF DISP.        -4.548E-07   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -4.548E-07   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 ESTIMATE OF DISP.    CORRECTION    7.688E-12
          FORCE     EQUILIB. ACCEPTED BASED ON SMALL RESIDUAL AND ESTIMATED CORRECTION

 AVERAGE MOMENT                     1.015E-07   TIME AVG. MOMENT      1.015E-07
 LARGEST SCALED RESIDUAL MOMENT     2.371E-07   AT NODE          2   DOF  6
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT     2.371E-07
 LARGEST INCREMENT OF ROTATION     -6.020E-09   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION    -6.020E-09   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.6s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     2


 AVERAGE FORCE                      1.565E-04   TIME AVG. FORCE       1.140E-04
 LARGEST SCALED RESIDUAL FORCE     -4.422E-08   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE     -4.422E-08
 LARGEST INCREMENT OF DISP.        -4.548E-07   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -1.812E-11   AT NODE      11567   DOF  2
   INSTANCE: SHELL-1                                                                         
          THE FORCE     EQUILIBRIUM EQUATIONS HAVE CONVERGED

 AVERAGE MOMENT                     1.015E-07   TIME AVG. MOMENT      1.015E-07
 LARGEST SCALED RESIDUAL MOMENT    -3.090E-07   AT NODE          2   DOF  6
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT    -3.090E-07
 LARGEST INCREMENT OF ROTATION     -6.020E-09   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION     3.929E-12   AT NODE      38628   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.6s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     3


 AVERAGE FORCE                      1.565E-04   TIME AVG. FORCE       1.140E-04
 LARGEST SCALED RESIDUAL FORCE      2.262E-08   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE      2.262E-08
 LARGEST INCREMENT OF DISP.        -4.548E-07   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.        1.286E-11   AT NODE       9125   DOF  2
   INSTANCE: SHELL-1                                                                         
          THE FORCE     EQUILIBRIUM EQUATIONS HAVE CONVERGED

 AVERAGE MOMENT                     1.015E-07   TIME AVG. MOMENT      1.015E-07
 LARGEST SCALED RESIDUAL MOMENT     2.473E-08   AT NODE          2   DOF  5
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT     2.473E-08
 LARGEST INCREMENT OF ROTATION     -6.020E-09   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION    -3.817E-12   AT NODE      13869   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.6s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     4


 AVERAGE FORCE                      1.565E-04   TIME AVG. FORCE       1.140E-04
 LARGEST SCALED RESIDUAL FORCE     -1.620E-08   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE     -1.620E-08
 LARGEST INCREMENT OF DISP.        -4.548E-07   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -1.690E-11   AT NODE      33150   DOF  2
   INSTANCE: SHELL-1                                                                         
          THE FORCE     EQUILIBRIUM EQUATIONS HAVE CONVERGED

 AVERAGE MOMENT                     1.015E-07   TIME AVG. MOMENT      1.015E-07
 LARGEST SCALED RESIDUAL MOMENT    -3.943E-07   AT NODE          2   DOF  5
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT    -3.943E-07
 LARGEST INCREMENT OF ROTATION     -6.020E-09   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION     5.190E-12   AT NODE      33005   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.


 ***NOTE: THE SOLUTION APPEARS TO BE DIVERGING. CONVERGENCE IS JUDGED UNLIKELY.


  INCREMENT    10 STARTS. ATTEMPT NUMBER  2
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.6s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     1


 AVERAGE FORCE                      1.550E-04   TIME AVG. FORCE       1.138E-04
 LARGEST SCALED RESIDUAL FORCE      8.928E-09   AT NODE      52604   DOF  1
   INSTANCE: SHELL-1                                                                         
  CORRESPONDING RESIDUAL FORCE      8.928E-09
 LARGEST INCREMENT OF DISP.        -1.706E-07   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -1.706E-07   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 ESTIMATE OF DISP.    CORRECTION    2.644E-12
          FORCE     EQUILIB. ACCEPTED BASED ON SMALL RESIDUAL AND ESTIMATED CORRECTION

 AVERAGE MOMENT                     1.005E-07   TIME AVG. MOMENT      1.005E-07
 LARGEST SCALED RESIDUAL MOMENT     5.003E-07   AT NODE          2   DOF  6
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT     5.003E-07
 LARGEST INCREMENT OF ROTATION     -2.257E-09   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION    -2.257E-09   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.9s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     2


 AVERAGE FORCE                      1.550E-04   TIME AVG. FORCE       1.138E-04
 LARGEST SCALED RESIDUAL FORCE      4.469E-08   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE      4.469E-08
 LARGEST INCREMENT OF DISP.        -1.706E-07   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -1.804E-11   AT NODE      12121   DOF  2
   INSTANCE: SHELL-1                                                                         
          THE FORCE     EQUILIBRIUM EQUATIONS HAVE CONVERGED

 AVERAGE MOMENT                     1.005E-07   TIME AVG. MOMENT      1.005E-07
 LARGEST SCALED RESIDUAL MOMENT    -3.348E-07   AT NODE          2   DOF  5
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT    -3.348E-07
 LARGEST INCREMENT OF ROTATION     -2.257E-09   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION     4.397E-12   AT NODE      36398   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.9s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     3


 AVERAGE FORCE                      1.550E-04   TIME AVG. FORCE       1.138E-04
 LARGEST SCALED RESIDUAL FORCE     -1.247E-07   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE     -1.247E-07
 LARGEST INCREMENT OF DISP.        -1.706E-07   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.        1.628E-11   AT NODE      36480   DOF  2
   INSTANCE: SHELL-1                                                                         
          THE FORCE     EQUILIBRIUM EQUATIONS HAVE CONVERGED

 AVERAGE MOMENT                     1.005E-07   TIME AVG. MOMENT      1.005E-07
 LARGEST SCALED RESIDUAL MOMENT    -4.184E-07   AT NODE          2   DOF  5
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT    -4.184E-07
 LARGEST INCREMENT OF ROTATION     -2.257E-09   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION     4.134E-12   AT NODE      32417   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  2.0s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     4


 AVERAGE FORCE                      1.550E-04   TIME AVG. FORCE       1.138E-04
 LARGEST SCALED RESIDUAL FORCE      1.201E-07   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE      1.201E-07
 LARGEST INCREMENT OF DISP.        -1.706E-07   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -2.094E-11   AT NODE      36480   DOF  2
   INSTANCE: SHELL-1                                                                         
          THE FORCE     EQUILIBRIUM EQUATIONS HAVE CONVERGED

 AVERAGE MOMENT                     1.005E-07   TIME AVG. MOMENT      1.005E-07
 LARGEST SCALED RESIDUAL MOMENT     7.670E-07   AT NODE          2   DOF  5
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT     7.670E-07
 LARGEST INCREMENT OF ROTATION     -2.258E-09   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION     3.987E-12   AT NODE      36743   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.


 ***NOTE: THE SOLUTION APPEARS TO BE DIVERGING. CONVERGENCE IS JUDGED UNLIKELY.


  INCREMENT    10 STARTS. ATTEMPT NUMBER  3
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.8s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     1


 AVERAGE FORCE                      1.541E-04   TIME AVG. FORCE       1.137E-04
 LARGEST SCALED RESIDUAL FORCE      8.734E-09   AT NODE      52604   DOF  1
   INSTANCE: SHELL-1                                                                         
  CORRESPONDING RESIDUAL FORCE      8.734E-09
 LARGEST INCREMENT OF DISP.        -1.599E-08   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -1.599E-08   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
          FORCE     EQUILIB. ACCEPTED BASED ON SMALL RESIDUAL AND SMALL MAGNITUDE
           OF THE INCREMENT OF DISPLACEMENT

 AVERAGE MOMENT                     9.998E-08   TIME AVG. MOMENT      1.000E-02
 LARGEST SCALED RESIDUAL MOMENT    -2.548E-07   AT NODE          2   DOF  5
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT    -2.548E-07
 LARGEST INCREMENT OF ROTATION     -2.116E-10   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION    -2.116E-10   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
          ALL ROTATION CORRECTIONS ARE ZERO
          ARC LENGTH INCREMENT MAY NOW INCREASE TO    1.466E-05

 ITERATION SUMMARY FOR THE INCREMENT:   1 TOTAL ITERATIONS, OF WHICH
   0 ARE SEVERE DISCONTINUITY ITERATIONS AND  1 ARE EQUILIBRIUM ITERATIONS.


                                INCREMENT    10 SUMMARY


     CURRENT LOAD PROPORTIONALITY FACTOR         1.9312E-04
     TOTAL ARC LENGTH   1.103E-02, INCREMENT OF ARC LENGTH   9.777E-06


  INCREMENT    11 STARTS. ATTEMPT NUMBER  1
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.6s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     1


 AVERAGE FORCE                      1.542E-04   TIME AVG. FORCE       1.174E-04
 LARGEST SCALED RESIDUAL FORCE      1.082E-08   AT NODE      52103   DOF  1
   INSTANCE: SHELL-1                                                                         
  CORRESPONDING RESIDUAL FORCE      1.082E-08
 LARGEST INCREMENT OF DISP.        -2.399E-08   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -2.399E-08   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 ESTIMATE OF DISP.    CORRECTION    3.216E-12
          FORCE     EQUILIB. ACCEPTED BASED ON SMALL RESIDUAL AND ESTIMATED CORRECTION

 AVERAGE MOMENT                     1.001E-07   TIME AVG. MOMENT      1.001E-07
 LARGEST SCALED RESIDUAL MOMENT    -5.919E-07   AT NODE          2   DOF  5
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT    -5.919E-07
 LARGEST INCREMENT OF ROTATION     -3.174E-10   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION    -3.174E-10   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.6s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     2


 AVERAGE FORCE                      1.542E-04   TIME AVG. FORCE       1.174E-04
 LARGEST SCALED RESIDUAL FORCE      9.341E-08   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE      9.341E-08
 LARGEST INCREMENT OF DISP.        -2.399E-08   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.        1.952E-11   AT NODE      38705   DOF  2
   INSTANCE: SHELL-1                                                                         
          THE FORCE     EQUILIBRIUM EQUATIONS HAVE CONVERGED

 AVERAGE MOMENT                     1.001E-07   TIME AVG. MOMENT      1.001E-07
 LARGEST SCALED RESIDUAL MOMENT    -5.197E-07   AT NODE          2   DOF  6
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT    -5.197E-07
 LARGEST INCREMENT OF ROTATION     -3.179E-10   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION     4.208E-12   AT NODE       4421   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.6s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     3


 AVERAGE FORCE                      1.542E-04   TIME AVG. FORCE       1.174E-04
 LARGEST SCALED RESIDUAL FORCE      2.101E-08   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE      2.101E-08
 LARGEST INCREMENT OF DISP.        -2.398E-08   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.        1.414E-11   AT NODE       3056   DOF  3
   INSTANCE: SHELL-1                                                                         
          THE FORCE     EQUILIBRIUM EQUATIONS HAVE CONVERGED

 AVERAGE MOMENT                     1.001E-07   TIME AVG. MOMENT      1.001E-07
 LARGEST SCALED RESIDUAL MOMENT     6.684E-07   AT NODE          2   DOF  6
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT     6.684E-07
 LARGEST INCREMENT OF ROTATION     -3.175E-10   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION     4.194E-12   AT NODE      32381   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.6s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     4


 AVERAGE FORCE                      1.542E-04   TIME AVG. FORCE       1.174E-04
 LARGEST SCALED RESIDUAL FORCE     -5.572E-08   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE     -5.572E-08
 LARGEST INCREMENT OF DISP.        -2.399E-08   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -1.566E-11   AT NODE       3051   DOF  3
   INSTANCE: SHELL-1                                                                         
          THE FORCE     EQUILIBRIUM EQUATIONS HAVE CONVERGED

 AVERAGE MOMENT                     1.001E-07   TIME AVG. MOMENT      1.001E-07
 LARGEST SCALED RESIDUAL MOMENT    -1.152E-06   AT NODE          2   DOF  6
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT    -1.152E-06
 LARGEST INCREMENT OF ROTATION     -3.173E-10   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION    -3.458E-12   AT NODE      37271   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.


 ***NOTE: THE SOLUTION APPEARS TO BE DIVERGING. CONVERGENCE IS JUDGED UNLIKELY.


  INCREMENT    11 STARTS. ATTEMPT NUMBER  2
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.8s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     1


 AVERAGE FORCE                      1.542E-04   TIME AVG. FORCE       1.174E-04
 LARGEST SCALED RESIDUAL FORCE      2.610E-08   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE      2.610E-08
 LARGEST INCREMENT OF DISP.        -8.995E-09   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -8.995E-09   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
          FORCE     EQUILIB. ACCEPTED BASED ON SMALL RESIDUAL AND SMALL MAGNITUDE
           OF THE INCREMENT OF DISPLACEMENT

 AVERAGE MOMENT                     1.000E-07   TIME AVG. MOMENT      1.000E-07
 LARGEST SCALED RESIDUAL MOMENT     2.394E-07   AT NODE          2   DOF  6
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT     2.394E-07
 LARGEST INCREMENT OF ROTATION     -1.190E-10   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION    -1.190E-10   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  2.1s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     2


 AVERAGE FORCE                      1.542E-04   TIME AVG. FORCE       1.174E-04
 LARGEST SCALED RESIDUAL FORCE      1.054E-08   AT NODE      52044   DOF  1
   INSTANCE: SHELL-1                                                                         
  CORRESPONDING RESIDUAL FORCE      1.054E-08
 LARGEST INCREMENT OF DISP.        -8.995E-09   AT NODE        968   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -1.783E-11   AT NODE      10493   DOF  2
   INSTANCE: SHELL-1                                                                         
          THE FORCE     EQUILIBRIUM EQUATIONS HAVE CONVERGED

 AVERAGE MOMENT                     1.000E-07   TIME AVG. MOMENT      1.000E-07
 LARGEST SCALED RESIDUAL MOMENT    -5.700E-07   AT NODE          2   DOF  5
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT    -5.700E-07
 LARGEST INCREMENT OF ROTATION     -1.193E-10   AT NODE       3873   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION    -4.759E-12   AT NODE      11114   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.9s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     3


 AVERAGE FORCE                      1.542E-04   TIME AVG. FORCE       1.174E-04
 LARGEST SCALED RESIDUAL FORCE     -5.220E-08   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE     -5.220E-08
 LARGEST INCREMENT OF DISP.        -8.995E-09   AT NODE        977   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.        1.515E-11   AT NODE      38034   DOF  2
   INSTANCE: SHELL-1                                                                         
          THE FORCE     EQUILIBRIUM EQUATIONS HAVE CONVERGED

 AVERAGE MOMENT                     1.000E-07   TIME AVG. MOMENT      1.000E-07
 LARGEST SCALED RESIDUAL MOMENT     1.523E-07   AT NODE          2   DOF  5
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT     1.523E-07
 LARGEST INCREMENT OF ROTATION      1.189E-10   AT NODE       2399   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION     3.958E-12   AT NODE      11114   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.8s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     4


 AVERAGE FORCE                      1.542E-04   TIME AVG. FORCE       1.174E-04
 LARGEST SCALED RESIDUAL FORCE      1.199E-07   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE      1.199E-07
 LARGEST INCREMENT OF DISP.        -8.995E-09   AT NODE        975   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -1.593E-11   AT NODE      34999   DOF  2
   INSTANCE: SHELL-1                                                                         
          THE FORCE     EQUILIBRIUM EQUATIONS HAVE CONVERGED

 AVERAGE MOMENT                     1.000E-07   TIME AVG. MOMENT      1.000E-07
 LARGEST SCALED RESIDUAL MOMENT    -1.579E-07   AT NODE          2   DOF  6
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT    -1.579E-07
 LARGEST INCREMENT OF ROTATION      1.189E-10   AT NODE       2399   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION    -4.186E-12   AT NODE      12816   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.7s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     5


 AVERAGE FORCE                      1.542E-04   TIME AVG. FORCE       1.174E-04
 LARGEST SCALED RESIDUAL FORCE     -1.065E-08   AT NODE      52017   DOF  1
   INSTANCE: SHELL-1                                                                         
  CORRESPONDING RESIDUAL FORCE     -1.065E-08
 LARGEST INCREMENT OF DISP.        -8.995E-09   AT NODE        968   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.        1.980E-11   AT NODE      12011   DOF  2
   INSTANCE: SHELL-1                                                                         
          THE FORCE     EQUILIBRIUM EQUATIONS HAVE CONVERGED

 AVERAGE MOMENT                     1.000E-07   TIME AVG. MOMENT      1.000E-07
 LARGEST SCALED RESIDUAL MOMENT    -8.626E-07   AT NODE          2   DOF  5
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT    -8.626E-07
 LARGEST INCREMENT OF ROTATION     -1.198E-10   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION     4.137E-12   AT NODE      13869   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.


 ***NOTE: THE SOLUTION APPEARS TO BE DIVERGING. CONVERGENCE IS JUDGED UNLIKELY.


  INCREMENT    11 STARTS. ATTEMPT NUMBER  3
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.6s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     1


 AVERAGE FORCE                      1.541E-04   TIME AVG. FORCE       1.174E-04
 LARGEST SCALED RESIDUAL FORCE      1.287E-07   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE      1.287E-07
 LARGEST INCREMENT OF DISP.        -8.432E-10   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -8.432E-10   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
          FORCE     EQUILIB. ACCEPTED BASED ON SMALL RESIDUAL AND SMALL MAGNITUDE
           OF THE INCREMENT OF DISPLACEMENT

 AVERAGE MOMENT                     9.999E-08   TIME AVG. MOMENT      1.000E-02
 LARGEST SCALED RESIDUAL MOMENT    -5.073E-07   AT NODE          2   DOF  5
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT    -5.073E-07
 LARGEST INCREMENT OF ROTATION     -1.116E-11   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION    -1.116E-11   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
          ALL ROTATION CORRECTIONS ARE ZERO
          ARC LENGTH INCREMENT MAY NOW INCREASE TO    1.375E-06

 ITERATION SUMMARY FOR THE INCREMENT:   1 TOTAL ITERATIONS, OF WHICH
   0 ARE SEVERE DISCONTINUITY ITERATIONS AND  1 ARE EQUILIBRIUM ITERATIONS.


                                INCREMENT    11 SUMMARY


     CURRENT LOAD PROPORTIONALITY FACTOR         1.9313E-04
     TOTAL ARC LENGTH   1.103E-02, INCREMENT OF ARC LENGTH   9.166E-07


  INCREMENT    12 STARTS. ATTEMPT NUMBER  1
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.6s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     1


 AVERAGE FORCE                      1.541E-04   TIME AVG. FORCE       1.205E-04
 LARGEST SCALED RESIDUAL FORCE      2.877E-07   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE      2.877E-07
 LARGEST INCREMENT OF DISP.        -1.265E-09   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -1.265E-09   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
          FORCE     EQUILIB. ACCEPTED BASED ON SMALL RESIDUAL AND SMALL MAGNITUDE
           OF THE INCREMENT OF DISPLACEMENT

 AVERAGE MOMENT                     9.999E-08   TIME AVG. MOMENT      1.000E-02
 LARGEST SCALED RESIDUAL MOMENT    -1.136E-07   AT NODE          2   DOF  6
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT    -1.136E-07
 LARGEST INCREMENT OF ROTATION     -1.674E-11   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION    -1.674E-11   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
          ALL ROTATION CORRECTIONS ARE ZERO
          ARC LENGTH INCREMENT MAY NOW INCREASE TO    2.062E-06

 ITERATION SUMMARY FOR THE INCREMENT:   1 TOTAL ITERATIONS, OF WHICH
   0 ARE SEVERE DISCONTINUITY ITERATIONS AND  1 ARE EQUILIBRIUM ITERATIONS.


                                INCREMENT    12 SUMMARY


     CURRENT LOAD PROPORTIONALITY FACTOR         1.9314E-04
     TOTAL ARC LENGTH   1.103E-02, INCREMENT OF ARC LENGTH   1.375E-06


  INCREMENT    13 STARTS. ATTEMPT NUMBER  1
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.9s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     1


 AVERAGE FORCE                      1.541E-04   TIME AVG. FORCE       1.231E-04
 LARGEST SCALED RESIDUAL FORCE      4.481E-07   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE      4.481E-07
 LARGEST INCREMENT OF DISP.        -1.897E-09   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -1.897E-09   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
          FORCE     EQUILIB. ACCEPTED BASED ON SMALL RESIDUAL AND SMALL MAGNITUDE
           OF THE INCREMENT OF DISPLACEMENT

 AVERAGE MOMENT                     1.000E-07   TIME AVG. MOMENT      1.000E-02
 LARGEST SCALED RESIDUAL MOMENT     4.379E-07   AT NODE          2   DOF  6
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT     4.379E-07
 LARGEST INCREMENT OF ROTATION     -2.511E-11   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION    -2.511E-11   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
          ALL ROTATION CORRECTIONS ARE ZERO
          ARC LENGTH INCREMENT MAY NOW INCREASE TO    3.093E-06

 ITERATION SUMMARY FOR THE INCREMENT:   1 TOTAL ITERATIONS, OF WHICH
   0 ARE SEVERE DISCONTINUITY ITERATIONS AND  1 ARE EQUILIBRIUM ITERATIONS.


                                INCREMENT    13 SUMMARY


     CURRENT LOAD PROPORTIONALITY FACTOR         1.9315E-04
     TOTAL ARC LENGTH   1.103E-02, INCREMENT OF ARC LENGTH   2.062E-06


  INCREMENT    14 STARTS. ATTEMPT NUMBER  1
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  2.0s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     1


 AVERAGE FORCE                      1.542E-04   TIME AVG. FORCE       1.253E-04
 LARGEST SCALED RESIDUAL FORCE      4.558E-07   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE      4.558E-07
 LARGEST INCREMENT OF DISP.        -2.846E-09   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -2.846E-09   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
          FORCE     EQUILIB. ACCEPTED BASED ON SMALL RESIDUAL AND SMALL MAGNITUDE
           OF THE INCREMENT OF DISPLACEMENT

 AVERAGE MOMENT                     1.000E-07   TIME AVG. MOMENT      1.000E-07
 LARGEST SCALED RESIDUAL MOMENT     3.563E-07   AT NODE          2   DOF  6
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT     3.563E-07
 LARGEST INCREMENT OF ROTATION     -3.766E-11   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION    -3.766E-11   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  2.0s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     2


 AVERAGE FORCE                      1.542E-04   TIME AVG. FORCE       1.253E-04
 LARGEST SCALED RESIDUAL FORCE      1.023E-08   AT NODE      52065   DOF  1
   INSTANCE: SHELL-1                                                                         
  CORRESPONDING RESIDUAL FORCE      1.023E-08
 LARGEST INCREMENT OF DISP.        -2.846E-09   AT NODE        958   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -1.965E-11   AT NODE       9461   DOF  2
   INSTANCE: SHELL-1                                                                         
          THE FORCE     EQUILIBRIUM EQUATIONS HAVE CONVERGED

 AVERAGE MOMENT                     1.000E-07   TIME AVG. MOMENT      1.000E-07
 LARGEST SCALED RESIDUAL MOMENT    -5.396E-07   AT NODE          2   DOF  5
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT    -5.396E-07
 LARGEST INCREMENT OF ROTATION      3.642E-11   AT NODE         26   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION     7.129E-12   AT NODE       2448   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.9s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     3


 AVERAGE FORCE                      1.542E-04   TIME AVG. FORCE       1.253E-04
 LARGEST SCALED RESIDUAL FORCE      2.766E-08   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE      2.766E-08
 LARGEST INCREMENT OF DISP.        -2.846E-09   AT NODE        960   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -2.046E-11   AT NODE      38514   DOF  2
   INSTANCE: SHELL-1                                                                         
          THE FORCE     EQUILIBRIUM EQUATIONS HAVE CONVERGED

 AVERAGE MOMENT                     1.000E-07   TIME AVG. MOMENT      1.000E-07
 LARGEST SCALED RESIDUAL MOMENT     6.694E-07   AT NODE          2   DOF  5
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT     6.694E-07
 LARGEST INCREMENT OF ROTATION      3.710E-11   AT NODE       1949   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION    -3.331E-12   AT NODE      10633   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.6s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     4


 AVERAGE FORCE                      1.542E-04   TIME AVG. FORCE       1.253E-04
 LARGEST SCALED RESIDUAL FORCE      7.709E-08   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE      7.709E-08
 LARGEST INCREMENT OF DISP.        -2.846E-09   AT NODE        959   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.        1.789E-11   AT NODE        190   DOF  2
   INSTANCE: SHELL-1                                                                         
          THE FORCE     EQUILIBRIUM EQUATIONS HAVE CONVERGED

 AVERAGE MOMENT                     1.000E-07   TIME AVG. MOMENT      1.000E-07
 LARGEST SCALED RESIDUAL MOMENT    -3.332E-07   AT NODE          2   DOF  6
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT    -3.332E-07
 LARGEST INCREMENT OF ROTATION      3.658E-11   AT NODE       1949   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION    -3.878E-12   AT NODE      32757   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.6s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     5


 AVERAGE FORCE                      1.542E-04   TIME AVG. FORCE       1.253E-04
 LARGEST SCALED RESIDUAL FORCE     -1.657E-07   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE     -1.657E-07
 LARGEST INCREMENT OF DISP.        -2.846E-09   AT NODE        957   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -1.800E-11   AT NODE       3097   DOF  3
   INSTANCE: SHELL-1                                                                         
          THE FORCE     EQUILIBRIUM EQUATIONS HAVE CONVERGED

 AVERAGE MOMENT                     1.000E-07   TIME AVG. MOMENT      1.000E-07
 LARGEST SCALED RESIDUAL MOMENT     6.136E-07   AT NODE          2   DOF  6
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT     6.136E-07
 LARGEST INCREMENT OF ROTATION      3.691E-11   AT NODE       1949   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION     3.676E-12   AT NODE      38093   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.6s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     6


 AVERAGE FORCE                      1.542E-04   TIME AVG. FORCE       1.253E-04
 LARGEST SCALED RESIDUAL FORCE      8.739E-08   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE      8.739E-08
 LARGEST INCREMENT OF DISP.        -2.846E-09   AT NODE        957   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -1.245E-11   AT NODE      14712   DOF  2
   INSTANCE: SHELL-1                                                                         
          THE FORCE     EQUILIBRIUM EQUATIONS HAVE CONVERGED

 AVERAGE MOMENT                     1.000E-07   TIME AVG. MOMENT      1.000E-07
 LARGEST SCALED RESIDUAL MOMENT    -9.511E-07   AT NODE          2   DOF  6
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT    -9.511E-07
 LARGEST INCREMENT OF ROTATION      3.656E-11   AT NODE       1949   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION     3.849E-12   AT NODE      33562   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.


 ***NOTE: THE SOLUTION APPEARS TO BE DIVERGING. CONVERGENCE IS JUDGED UNLIKELY.


  INCREMENT    14 STARTS. ATTEMPT NUMBER  2
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.6s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     1


 AVERAGE FORCE                      1.541E-04   TIME AVG. FORCE       1.253E-04
 LARGEST SCALED RESIDUAL FORCE      6.080E-07   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE      6.080E-07
 LARGEST INCREMENT OF DISP.        -1.067E-09   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -1.067E-09   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
          FORCE     EQUILIB. ACCEPTED BASED ON SMALL RESIDUAL AND SMALL MAGNITUDE
           OF THE INCREMENT OF DISPLACEMENT

 AVERAGE MOMENT                     1.000E-07   TIME AVG. MOMENT      1.000E-07
 LARGEST SCALED RESIDUAL MOMENT     5.690E-07   AT NODE          2   DOF  6
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT     5.690E-07
 LARGEST INCREMENT OF ROTATION     -1.412E-11   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION    -1.412E-11   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.7s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     2


 AVERAGE FORCE                      1.541E-04   TIME AVG. FORCE       1.253E-04
 LARGEST SCALED RESIDUAL FORCE      3.032E-07   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE      3.032E-07
 LARGEST INCREMENT OF DISP.        -1.470E-09   AT NODE        952   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -4.029E-10   AT NODE        950   DOF  1
   INSTANCE: SHELL-1                                                                         
          FORCE     EQUILIB. ACCEPTED BASED ON SMALL RESIDUAL AND SMALL MAGNITUDE
           OF THE INCREMENT OF DISPLACEMENT

 AVERAGE MOMENT                     1.000E-07   TIME AVG. MOMENT      1.000E-07
 LARGEST SCALED RESIDUAL MOMENT     8.289E-07   AT NODE          2   DOF  5
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT     8.289E-07
 LARGEST INCREMENT OF ROTATION      1.859E-11   AT NODE         26   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION     1.034E-11   AT NODE      48379   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.6s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     3


 AVERAGE FORCE                      1.541E-04   TIME AVG. FORCE       1.253E-04
 LARGEST SCALED RESIDUAL FORCE     -4.001E-07   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE     -4.001E-07
 LARGEST INCREMENT OF DISP.        -1.470E-09   AT NODE        947   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -1.812E-11   AT NODE       2117   DOF  2
   INSTANCE: SHELL-1                                                                         
          FORCE     EQUILIB. ACCEPTED BASED ON SMALL RESIDUAL AND SMALL MAGNITUDE
           OF THE INCREMENT OF DISPLACEMENT

 AVERAGE MOMENT                     1.000E-07   TIME AVG. MOMENT      1.000E-07
 LARGEST SCALED RESIDUAL MOMENT    -1.532E-06   AT NODE          2   DOF  5
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT    -1.532E-06
 LARGEST INCREMENT OF ROTATION      2.256E-11   AT NODE       1949   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION     1.277E-11   AT NODE      31588   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.6s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     4


 AVERAGE FORCE                      1.541E-04   TIME AVG. FORCE       1.253E-04
 LARGEST SCALED RESIDUAL FORCE      5.302E-07   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE      5.302E-07
 LARGEST INCREMENT OF DISP.        -1.470E-09   AT NODE        951   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.        2.305E-11   AT NODE      31629   DOF  2
   INSTANCE: SHELL-1                                                                         
          FORCE     EQUILIB. ACCEPTED BASED ON SMALL RESIDUAL AND SMALL MAGNITUDE
           OF THE INCREMENT OF DISPLACEMENT

 AVERAGE MOMENT                     1.000E-07   TIME AVG. MOMENT      1.000E-07
 LARGEST SCALED RESIDUAL MOMENT     9.061E-07   AT NODE          2   DOF  5
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT     9.061E-07
 LARGEST INCREMENT OF ROTATION      1.940E-11   AT NODE       7571   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION    -2.274E-11   AT NODE      31628   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.6s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     5


 AVERAGE FORCE                      1.541E-04   TIME AVG. FORCE       1.253E-04
 LARGEST SCALED RESIDUAL FORCE     -4.017E-07   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE     -4.017E-07
 LARGEST INCREMENT OF DISP.        -1.470E-09   AT NODE        947   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.        3.022E-11   AT NODE      31655   DOF  3
   INSTANCE: SHELL-1                                                                         
          FORCE     EQUILIB. ACCEPTED BASED ON SMALL RESIDUAL AND SMALL MAGNITUDE
           OF THE INCREMENT OF DISPLACEMENT

 AVERAGE MOMENT                     1.000E-07   TIME AVG. MOMENT      1.000E-07
 LARGEST SCALED RESIDUAL MOMENT     9.713E-07   AT NODE          2   DOF  6
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT     9.713E-07
 LARGEST INCREMENT OF ROTATION     -2.293E-11   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION     1.805E-11   AT NODE      31656   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.6s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     6


 AVERAGE FORCE                      1.541E-04   TIME AVG. FORCE       1.253E-04
 LARGEST SCALED RESIDUAL FORCE      4.060E-07   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE      4.060E-07
 LARGEST INCREMENT OF DISP.        -1.470E-09   AT NODE        950   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.        3.108E-11   AT NODE      31667   DOF  2
   INSTANCE: SHELL-1                                                                         
          FORCE     EQUILIB. ACCEPTED BASED ON SMALL RESIDUAL AND SMALL MAGNITUDE
           OF THE INCREMENT OF DISPLACEMENT

 AVERAGE MOMENT                     1.000E-07   TIME AVG. MOMENT      1.000E-07
 LARGEST SCALED RESIDUAL MOMENT    -1.467E-06   AT NODE          2   DOF  6
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT    -1.467E-06
 LARGEST INCREMENT OF ROTATION      1.840E-11   AT NODE       1949   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION     1.931E-11   AT NODE       7495   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.


 ***NOTE: THE SOLUTION APPEARS TO BE DIVERGING. CONVERGENCE IS JUDGED UNLIKELY.


  INCREMENT    14 STARTS. ATTEMPT NUMBER  3
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.9s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     1


 AVERAGE FORCE                      1.541E-04   TIME AVG. FORCE       1.253E-04
 LARGEST SCALED RESIDUAL FORCE      4.643E-07   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE      4.643E-07
 LARGEST INCREMENT OF DISP.        -1.001E-10   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -1.001E-10   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
          FORCE     EQUILIB. ACCEPTED BASED ON SMALL RESIDUAL AND SMALL MAGNITUDE
           OF THE INCREMENT OF DISPLACEMENT

 AVERAGE MOMENT                     1.000E-07   TIME AVG. MOMENT      1.000E-02
 LARGEST SCALED RESIDUAL MOMENT    -5.401E-07   AT NODE          2   DOF  5
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT    -5.401E-07
 LARGEST INCREMENT OF ROTATION     -1.324E-12   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION    -1.324E-12   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
          ALL ROTATION CORRECTIONS ARE ZERO
          ARC LENGTH INCREMENT MAY NOW INCREASE TO    2.900E-07

 ITERATION SUMMARY FOR THE INCREMENT:   1 TOTAL ITERATIONS, OF WHICH
   0 ARE SEVERE DISCONTINUITY ITERATIONS AND  1 ARE EQUILIBRIUM ITERATIONS.


                                INCREMENT    14 SUMMARY


     CURRENT LOAD PROPORTIONALITY FACTOR         1.9315E-04
     TOTAL ARC LENGTH   1.103E-02, INCREMENT OF ARC LENGTH   1.933E-07


  INCREMENT    15 STARTS. ATTEMPT NUMBER  1
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.9s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     1


 AVERAGE FORCE                      1.541E-04   TIME AVG. FORCE       1.272E-04
 LARGEST SCALED RESIDUAL FORCE      4.743E-07   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE      4.743E-07
 LARGEST INCREMENT OF DISP.        -1.501E-10   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -1.501E-10   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
          FORCE     EQUILIB. ACCEPTED BASED ON SMALL RESIDUAL AND SMALL MAGNITUDE
           OF THE INCREMENT OF DISPLACEMENT

 AVERAGE MOMENT                     1.000E-07   TIME AVG. MOMENT      1.000E-02
 LARGEST SCALED RESIDUAL MOMENT    -3.543E-07   AT NODE          2   DOF  5
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT    -3.543E-07
 LARGEST INCREMENT OF ROTATION     -1.986E-12   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION    -1.986E-12   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
          ALL ROTATION CORRECTIONS ARE ZERO
          ARC LENGTH INCREMENT MAY NOW INCREASE TO    4.350E-07

 ITERATION SUMMARY FOR THE INCREMENT:   1 TOTAL ITERATIONS, OF WHICH
   0 ARE SEVERE DISCONTINUITY ITERATIONS AND  1 ARE EQUILIBRIUM ITERATIONS.


                                INCREMENT    15 SUMMARY


     CURRENT LOAD PROPORTIONALITY FACTOR         1.9315E-04
     TOTAL ARC LENGTH   1.103E-02, INCREMENT OF ARC LENGTH   2.900E-07


  INCREMENT    16 STARTS. ATTEMPT NUMBER  1
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.9s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     1


 AVERAGE FORCE                      1.541E-04   TIME AVG. FORCE       1.289E-04
 LARGEST SCALED RESIDUAL FORCE      5.150E-07   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE      5.150E-07
 LARGEST INCREMENT OF DISP.        -2.251E-10   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -2.251E-10   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
          FORCE     EQUILIB. ACCEPTED BASED ON SMALL RESIDUAL AND SMALL MAGNITUDE
           OF THE INCREMENT OF DISPLACEMENT

 AVERAGE MOMENT                     1.000E-07   TIME AVG. MOMENT      1.000E-07
 LARGEST SCALED RESIDUAL MOMENT    -8.854E-07   AT NODE          2   DOF  5
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT    -8.854E-07
 LARGEST INCREMENT OF ROTATION     -2.979E-12   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION    -2.979E-12   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.6s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     2


 AVERAGE FORCE                      1.541E-04   TIME AVG. FORCE       1.289E-04
 LARGEST SCALED RESIDUAL FORCE      6.583E-07   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE      6.583E-07
 LARGEST INCREMENT OF DISP.        -1.471E-09   AT NODE        957   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -1.245E-09   AT NODE        957   DOF  1
   INSTANCE: SHELL-1                                                                         
          FORCE     EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.

 AVERAGE MOMENT                     1.000E-07   TIME AVG. MOMENT      1.000E-07
 LARGEST SCALED RESIDUAL MOMENT    -4.526E-07   AT NODE          2   DOF  6
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT    -4.526E-07
 LARGEST INCREMENT OF ROTATION      1.945E-11   AT NODE         26   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION     1.668E-11   AT NODE         26   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.6s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     3


 AVERAGE FORCE                      1.541E-04   TIME AVG. FORCE       1.289E-04
 LARGEST SCALED RESIDUAL FORCE     -5.627E-07   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE     -5.627E-07
 LARGEST INCREMENT OF DISP.        -1.470E-09   AT NODE        947   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -2.248E-11   AT NODE       2991   DOF  3
   INSTANCE: SHELL-1                                                                         
          FORCE     EQUILIB. ACCEPTED BASED ON SMALL RESIDUAL AND SMALL MAGNITUDE
           OF THE INCREMENT OF DISPLACEMENT

 AVERAGE MOMENT                     1.000E-07   TIME AVG. MOMENT      1.000E-07
 LARGEST SCALED RESIDUAL MOMENT     9.393E-07   AT NODE          2   DOF  5
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT     9.393E-07
 LARGEST INCREMENT OF ROTATION     -1.975E-11   AT NODE       1430   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION     8.817E-12   AT NODE      31629   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.6s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     4


 AVERAGE FORCE                      1.541E-04   TIME AVG. FORCE       1.289E-04
 LARGEST SCALED RESIDUAL FORCE      4.959E-07   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE      4.959E-07
 LARGEST INCREMENT OF DISP.        -1.470E-09   AT NODE        959   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -2.533E-11   AT NODE        190   DOF  2
   INSTANCE: SHELL-1                                                                         
          FORCE     EQUILIB. ACCEPTED BASED ON SMALL RESIDUAL AND SMALL MAGNITUDE
           OF THE INCREMENT OF DISPLACEMENT

 AVERAGE MOMENT                     1.000E-07   TIME AVG. MOMENT      1.000E-07
 LARGEST SCALED RESIDUAL MOMENT     7.133E-07   AT NODE          2   DOF  6
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT     7.133E-07
 LARGEST INCREMENT OF ROTATION      2.043E-11   AT NODE      27918   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION     1.214E-11   AT NODE      24295   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.6s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     5


 AVERAGE FORCE                      1.541E-04   TIME AVG. FORCE       1.289E-04
 LARGEST SCALED RESIDUAL FORCE     -5.523E-07   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE     -5.523E-07
 LARGEST INCREMENT OF DISP.        -1.470E-09   AT NODE        957   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.        1.683E-11   AT NODE      39255   DOF  2
   INSTANCE: SHELL-1                                                                         
          FORCE     EQUILIB. ACCEPTED BASED ON SMALL RESIDUAL AND SMALL MAGNITUDE
           OF THE INCREMENT OF DISPLACEMENT

 AVERAGE MOMENT                     1.000E-07   TIME AVG. MOMENT      1.000E-07
 LARGEST SCALED RESIDUAL MOMENT    -8.030E-07   AT NODE          2   DOF  6
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT    -8.030E-07
 LARGEST INCREMENT OF ROTATION     -2.101E-11   AT NODE       1430   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION     1.687E-11   AT NODE      27932   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.7s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     6


 AVERAGE FORCE                      1.541E-04   TIME AVG. FORCE       1.289E-04
 LARGEST SCALED RESIDUAL FORCE      5.758E-07   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE      5.758E-07
 LARGEST INCREMENT OF DISP.        -1.470E-09   AT NODE        957   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.        2.090E-11   AT NODE       3803   DOF  3
   INSTANCE: SHELL-1                                                                         
          FORCE     EQUILIB. ACCEPTED BASED ON SMALL RESIDUAL AND SMALL MAGNITUDE
           OF THE INCREMENT OF DISPLACEMENT

 AVERAGE MOMENT                     1.000E-07   TIME AVG. MOMENT      1.000E-07
 LARGEST SCALED RESIDUAL MOMENT    -1.035E-06   AT NODE          1   DOF  6
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT    -1.035E-06
 LARGEST INCREMENT OF ROTATION      1.958E-11   AT NODE       1949   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION     1.691E-11   AT NODE      51986   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.


 ***NOTE: THE SOLUTION APPEARS TO BE DIVERGING. CONVERGENCE IS JUDGED UNLIKELY.


  INCREMENT    16 STARTS. ATTEMPT NUMBER  2
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  2.0s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     1


 AVERAGE FORCE                      1.541E-04   TIME AVG. FORCE       1.289E-04
 LARGEST SCALED RESIDUAL FORCE      4.915E-07   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE      4.915E-07
 LARGEST INCREMENT OF DISP.        -8.442E-11   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -8.442E-11   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
          FORCE     EQUILIB. ACCEPTED BASED ON SMALL RESIDUAL AND SMALL MAGNITUDE
           OF THE INCREMENT OF DISPLACEMENT

 AVERAGE MOMENT                     1.000E-07   TIME AVG. MOMENT      1.000E-02
 LARGEST SCALED RESIDUAL MOMENT    -1.039E-07   AT NODE          2   DOF  5
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT    -1.039E-07
 LARGEST INCREMENT OF ROTATION     -1.117E-12   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION    -1.117E-12   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
          ALL ROTATION CORRECTIONS ARE ZERO
          ARC LENGTH INCREMENT MAY NOW INCREASE TO    1.631E-07

 ITERATION SUMMARY FOR THE INCREMENT:   1 TOTAL ITERATIONS, OF WHICH
   0 ARE SEVERE DISCONTINUITY ITERATIONS AND  1 ARE EQUILIBRIUM ITERATIONS.


                                INCREMENT    16 SUMMARY


     CURRENT LOAD PROPORTIONALITY FACTOR         1.9315E-04
     TOTAL ARC LENGTH   1.103E-02, INCREMENT OF ARC LENGTH   1.088E-07


  INCREMENT    17 STARTS. ATTEMPT NUMBER  1
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.9s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     1


 AVERAGE FORCE                      1.541E-04   TIME AVG. FORCE       1.304E-04
 LARGEST SCALED RESIDUAL FORCE      5.082E-07   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE      5.082E-07
 LARGEST INCREMENT OF DISP.        -1.266E-10   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -1.266E-10   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
          FORCE     EQUILIB. ACCEPTED BASED ON SMALL RESIDUAL AND SMALL MAGNITUDE
           OF THE INCREMENT OF DISPLACEMENT

 AVERAGE MOMENT                     1.000E-07   TIME AVG. MOMENT      1.000E-07
 LARGEST SCALED RESIDUAL MOMENT    -4.563E-07   AT NODE          2   DOF  5
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT    -4.563E-07
 LARGEST INCREMENT OF ROTATION     -1.676E-12   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION    -1.676E-12   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.8s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     2


 AVERAGE FORCE                      1.541E-04   TIME AVG. FORCE       1.304E-04
 LARGEST SCALED RESIDUAL FORCE      6.866E-07   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE      6.866E-07
 LARGEST INCREMENT OF DISP.        -1.470E-09   AT NODE        959   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -1.344E-09   AT NODE        959   DOF  1
   INSTANCE: SHELL-1                                                                         
          FORCE     EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.

 AVERAGE MOMENT                     1.000E-07   TIME AVG. MOMENT      1.000E-07
 LARGEST SCALED RESIDUAL MOMENT    -3.913E-07   AT NODE          2   DOF  5
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT    -3.913E-07
 LARGEST INCREMENT OF ROTATION      1.919E-11   AT NODE         26   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION     1.763E-11   AT NODE         26   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.6s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     3


 AVERAGE FORCE                      1.541E-04   TIME AVG. FORCE       1.304E-04
 LARGEST SCALED RESIDUAL FORCE     -6.800E-07   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE     -6.800E-07
 LARGEST INCREMENT OF DISP.        -1.470E-09   AT NODE        959   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.        1.776E-11   AT NODE      10161   DOF  2
   INSTANCE: SHELL-1                                                                         
          FORCE     EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.

 AVERAGE MOMENT                     1.000E-07   TIME AVG. MOMENT      1.000E-07
 LARGEST SCALED RESIDUAL MOMENT    -4.541E-07   AT NODE          2   DOF  6
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT    -4.541E-07
 LARGEST INCREMENT OF ROTATION      2.172E-11   AT NODE       1948   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION     8.070E-12   AT NODE      24309   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.6s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     4


 AVERAGE FORCE                      1.541E-04   TIME AVG. FORCE       1.304E-04
 LARGEST SCALED RESIDUAL FORCE      6.442E-07   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE      6.442E-07
 LARGEST INCREMENT OF DISP.        -1.470E-09   AT NODE        957   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -2.238E-11   AT NODE      31705   DOF  2
   INSTANCE: SHELL-1                                                                         
          FORCE     EQUILIB. ACCEPTED BASED ON SMALL RESIDUAL AND SMALL MAGNITUDE
           OF THE INCREMENT OF DISPLACEMENT

 AVERAGE MOMENT                     1.000E-07   TIME AVG. MOMENT      1.000E-07
 LARGEST SCALED RESIDUAL MOMENT     1.702E-06   AT NODE          2   DOF  6
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT     1.702E-06
 LARGEST INCREMENT OF ROTATION      2.030E-11   AT NODE      51980   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION     1.159E-11   AT NODE      24295   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.


 ***NOTE: THE SOLUTION APPEARS TO BE DIVERGING. CONVERGENCE IS JUDGED UNLIKELY.


  INCREMENT    17 STARTS. ATTEMPT NUMBER  2
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.6s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     1


 AVERAGE FORCE                      1.541E-04   TIME AVG. FORCE       1.304E-04
 LARGEST SCALED RESIDUAL FORCE      5.131E-07   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE      5.131E-07
 LARGEST INCREMENT OF DISP.        -4.749E-11   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -4.749E-11   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
          FORCE     EQUILIB. ACCEPTED BASED ON SMALL RESIDUAL AND SMALL MAGNITUDE
           OF THE INCREMENT OF DISPLACEMENT

 AVERAGE MOMENT                     1.000E-07   TIME AVG. MOMENT      1.000E-02
 LARGEST SCALED RESIDUAL MOMENT    -4.312E-07   AT NODE          2   DOF  5
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT    -4.312E-07
 LARGEST INCREMENT OF ROTATION     -6.285E-13   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION    -6.285E-13   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
          ALL ROTATION CORRECTIONS ARE ZERO
          ARC LENGTH INCREMENT MAY NOW INCREASE TO    6.117E-08

 ITERATION SUMMARY FOR THE INCREMENT:   1 TOTAL ITERATIONS, OF WHICH
   0 ARE SEVERE DISCONTINUITY ITERATIONS AND  1 ARE EQUILIBRIUM ITERATIONS.


                                INCREMENT    17 SUMMARY


     CURRENT LOAD PROPORTIONALITY FACTOR         1.9315E-04
     TOTAL ARC LENGTH   1.103E-02, INCREMENT OF ARC LENGTH   4.078E-08


  INCREMENT    18 STARTS. ATTEMPT NUMBER  1
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.7s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     1


 AVERAGE FORCE                      1.541E-04   TIME AVG. FORCE       1.317E-04
 LARGEST SCALED RESIDUAL FORCE      5.071E-07   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE      5.071E-07
 LARGEST INCREMENT OF DISP.        -7.123E-11   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -7.123E-11   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
          FORCE     EQUILIB. ACCEPTED BASED ON SMALL RESIDUAL AND SMALL MAGNITUDE
           OF THE INCREMENT OF DISPLACEMENT

 AVERAGE MOMENT                     1.000E-07   TIME AVG. MOMENT      1.000E-07
 LARGEST SCALED RESIDUAL MOMENT    -3.545E-07   AT NODE          2   DOF  6
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT    -3.545E-07
 LARGEST INCREMENT OF ROTATION     -9.427E-13   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION    -9.427E-13   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.8s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     2


 AVERAGE FORCE                      1.541E-04   TIME AVG. FORCE       1.317E-04
 LARGEST SCALED RESIDUAL FORCE      6.934E-07   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE      6.934E-07
 LARGEST INCREMENT OF DISP.        -1.470E-09   AT NODE        959   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -1.399E-09   AT NODE        959   DOF  1
   INSTANCE: SHELL-1                                                                         
          FORCE     EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.

 AVERAGE MOMENT                     1.000E-07   TIME AVG. MOMENT      1.000E-07
 LARGEST SCALED RESIDUAL MOMENT     8.952E-07   AT NODE          2   DOF  6
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT     8.952E-07
 LARGEST INCREMENT OF ROTATION      1.960E-11   AT NODE         26   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION     1.872E-11   AT NODE         26   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.9s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     3


 AVERAGE FORCE                      1.541E-04   TIME AVG. FORCE       1.317E-04
 LARGEST SCALED RESIDUAL FORCE     -5.713E-07   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE     -5.713E-07
 LARGEST INCREMENT OF DISP.        -1.470E-09   AT NODE        950   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.        3.227E-11   AT NODE      38329   DOF  2
   INSTANCE: SHELL-1                                                                         
          FORCE     EQUILIB. ACCEPTED BASED ON SMALL RESIDUAL AND SMALL MAGNITUDE
           OF THE INCREMENT OF DISPLACEMENT

 AVERAGE MOMENT                     1.000E-07   TIME AVG. MOMENT      1.000E-07
 LARGEST SCALED RESIDUAL MOMENT    -1.377E-06   AT NODE          2   DOF  6
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT    -1.377E-06
 LARGEST INCREMENT OF ROTATION     -1.968E-11   AT NODE       1430   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION    -6.984E-12   AT NODE      31544   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.9s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     4


 AVERAGE FORCE                      1.541E-04   TIME AVG. FORCE       1.317E-04
 LARGEST SCALED RESIDUAL FORCE      6.245E-07   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE      6.245E-07
 LARGEST INCREMENT OF DISP.        -1.470E-09   AT NODE        959   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -2.345E-11   AT NODE      35332   DOF  2
   INSTANCE: SHELL-1                                                                         
          FORCE     EQUILIB. ACCEPTED BASED ON SMALL RESIDUAL AND SMALL MAGNITUDE
           OF THE INCREMENT OF DISPLACEMENT

 AVERAGE MOMENT                     1.000E-07   TIME AVG. MOMENT      1.000E-07
 LARGEST SCALED RESIDUAL MOMENT     1.037E-06   AT NODE          2   DOF  6
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT     1.037E-06
 LARGEST INCREMENT OF ROTATION      2.021E-11   AT NODE      27918   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION     1.191E-11   AT NODE      24295   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.9s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     5


 AVERAGE FORCE                      1.541E-04   TIME AVG. FORCE       1.317E-04
 LARGEST SCALED RESIDUAL FORCE     -6.290E-07   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE     -6.290E-07
 LARGEST INCREMENT OF DISP.        -1.470E-09   AT NODE        947   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -2.304E-11   AT NODE       3691   DOF  3
   INSTANCE: SHELL-1                                                                         
          FORCE     EQUILIB. ACCEPTED BASED ON SMALL RESIDUAL AND SMALL MAGNITUDE
           OF THE INCREMENT OF DISPLACEMENT

 AVERAGE MOMENT                     1.000E-07   TIME AVG. MOMENT      1.000E-07
 LARGEST SCALED RESIDUAL MOMENT     6.012E-07   AT NODE          2   DOF  5
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT     6.012E-07
 LARGEST INCREMENT OF ROTATION     -2.102E-11   AT NODE       2898   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION    -1.735E-11   AT NODE      27931   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.6s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     6


 AVERAGE FORCE                      1.541E-04   TIME AVG. FORCE       1.317E-04
 LARGEST SCALED RESIDUAL FORCE      6.334E-07   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE      6.334E-07
 LARGEST INCREMENT OF DISP.        -1.470E-09   AT NODE        947   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.        1.955E-11   AT NODE      38218   DOF  2
   INSTANCE: SHELL-1                                                                         
          FORCE     EQUILIB. ACCEPTED BASED ON SMALL RESIDUAL AND SMALL MAGNITUDE
           OF THE INCREMENT OF DISPLACEMENT

 AVERAGE MOMENT                     1.000E-07   TIME AVG. MOMENT      1.000E-07
 LARGEST SCALED RESIDUAL MOMENT     2.548E-07   AT NODE          2   DOF  6
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT     2.548E-07
 LARGEST INCREMENT OF ROTATION      1.964E-11   AT NODE       7571   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION     1.779E-11   AT NODE      51986   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.7s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     7


 AVERAGE FORCE                      1.541E-04   TIME AVG. FORCE       1.317E-04
 LARGEST SCALED RESIDUAL FORCE     -7.057E-07   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE     -7.057E-07
 LARGEST INCREMENT OF DISP.        -1.470E-09   AT NODE        959   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -1.628E-11   AT NODE       2592   DOF  2
   INSTANCE: SHELL-1                                                                         
          FORCE     EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.

 AVERAGE MOMENT                     1.000E-07   TIME AVG. MOMENT      1.000E-07
 LARGEST SCALED RESIDUAL MOMENT    -6.941E-07   AT NODE          2   DOF  6
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT    -6.941E-07
 LARGEST INCREMENT OF ROTATION      2.010E-11   AT NODE      51980   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION    -1.123E-11   AT NODE      27936   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.


 ***NOTE: THE SOLUTION APPEARS TO BE DIVERGING. CONVERGENCE IS JUDGED UNLIKELY.


  INCREMENT    18 STARTS. ATTEMPT NUMBER  2
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.6s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     1


 AVERAGE FORCE                      1.541E-04   TIME AVG. FORCE       1.317E-04
 LARGEST SCALED RESIDUAL FORCE      5.118E-07   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE      5.118E-07
 LARGEST INCREMENT OF DISP.        -2.671E-11   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -2.671E-11   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
          FORCE     EQUILIB. ACCEPTED BASED ON SMALL RESIDUAL AND SMALL MAGNITUDE
           OF THE INCREMENT OF DISPLACEMENT

 AVERAGE MOMENT                     1.000E-07   TIME AVG. MOMENT      1.000E-07
 LARGEST SCALED RESIDUAL MOMENT    -4.539E-07   AT NODE          2   DOF  5
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT    -4.539E-07
 LARGEST INCREMENT OF ROTATION     -3.535E-13   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION    -3.535E-13   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.6s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     2


 AVERAGE FORCE                      1.541E-04   TIME AVG. FORCE       1.317E-04
 LARGEST SCALED RESIDUAL FORCE      6.756E-07   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE      6.756E-07
 LARGEST INCREMENT OF DISP.        -1.470E-09   AT NODE        975   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -1.443E-09   AT NODE        975   DOF  1
   INSTANCE: SHELL-1                                                                         
          FORCE     EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.

 AVERAGE MOMENT                     1.000E-07   TIME AVG. MOMENT      1.000E-07
 LARGEST SCALED RESIDUAL MOMENT    -1.668E-06   AT NODE          2   DOF  6
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT    -1.668E-06
 LARGEST INCREMENT OF ROTATION      1.913E-11   AT NODE         26   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION     1.880E-11   AT NODE         26   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.9s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     3


 AVERAGE FORCE                      1.541E-04   TIME AVG. FORCE       1.317E-04
 LARGEST SCALED RESIDUAL FORCE     -6.765E-07   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE     -6.765E-07
 LARGEST INCREMENT OF DISP.        -1.470E-09   AT NODE        952   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -1.649E-11   AT NODE       7940   DOF  2
   INSTANCE: SHELL-1                                                                         
          FORCE     EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.

 AVERAGE MOMENT                     1.000E-07   TIME AVG. MOMENT      1.000E-07
 LARGEST SCALED RESIDUAL MOMENT     7.522E-07   AT NODE          2   DOF  6
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT     7.522E-07
 LARGEST INCREMENT OF ROTATION      2.044E-11   AT NODE      31633   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION     7.881E-12   AT NODE      24309   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.9s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     4


 AVERAGE FORCE                      1.541E-04   TIME AVG. FORCE       1.317E-04
 LARGEST SCALED RESIDUAL FORCE      5.823E-07   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE      5.823E-07
 LARGEST INCREMENT OF DISP.        -1.470E-09   AT NODE        947   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -2.311E-11   AT NODE      33408   DOF  2
   INSTANCE: SHELL-1                                                                         
          FORCE     EQUILIB. ACCEPTED BASED ON SMALL RESIDUAL AND SMALL MAGNITUDE
           OF THE INCREMENT OF DISPLACEMENT

 AVERAGE MOMENT                     1.000E-07   TIME AVG. MOMENT      1.000E-07
 LARGEST SCALED RESIDUAL MOMENT     5.606E-07   AT NODE          2   DOF  6
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT     5.606E-07
 LARGEST INCREMENT OF ROTATION      2.020E-11   AT NODE      27918   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION    -1.202E-11   AT NODE       7570   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.9s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     5


 AVERAGE FORCE                      1.541E-04   TIME AVG. FORCE       1.317E-04
 LARGEST SCALED RESIDUAL FORCE     -5.036E-07   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE     -5.036E-07
 LARGEST INCREMENT OF DISP.        -1.470E-09   AT NODE        949   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.        2.433E-11   AT NODE      13972   DOF  2
   INSTANCE: SHELL-1                                                                         
          FORCE     EQUILIB. ACCEPTED BASED ON SMALL RESIDUAL AND SMALL MAGNITUDE
           OF THE INCREMENT OF DISPLACEMENT

 AVERAGE MOMENT                     1.000E-07   TIME AVG. MOMENT      1.000E-07
 LARGEST SCALED RESIDUAL MOMENT    -5.247E-07   AT NODE          2   DOF  5
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT    -5.247E-07
 LARGEST INCREMENT OF ROTATION     -2.176E-11   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION     1.688E-11   AT NODE      24296   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  2.0s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     6


 AVERAGE FORCE                      1.541E-04   TIME AVG. FORCE       1.317E-04
 LARGEST SCALED RESIDUAL FORCE      5.834E-07   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE      5.834E-07
 LARGEST INCREMENT OF DISP.        -1.470E-09   AT NODE        959   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -1.512E-11   AT NODE      29187   DOF  2
   INSTANCE: SHELL-1                                                                         
          FORCE     EQUILIB. ACCEPTED BASED ON SMALL RESIDUAL AND SMALL MAGNITUDE
           OF THE INCREMENT OF DISPLACEMENT

 AVERAGE MOMENT                     1.000E-07   TIME AVG. MOMENT      1.000E-07
 LARGEST SCALED RESIDUAL MOMENT     3.414E-07   AT NODE          2   DOF  5
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT     3.414E-07
 LARGEST INCREMENT OF ROTATION      1.965E-11   AT NODE       1949   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION     1.776E-11   AT NODE      27924   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.7s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     7


 AVERAGE FORCE                      1.541E-04   TIME AVG. FORCE       1.317E-04
 LARGEST SCALED RESIDUAL FORCE     -5.388E-07   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE     -5.388E-07
 LARGEST INCREMENT OF DISP.        -1.470E-09   AT NODE        958   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.        1.994E-11   AT NODE      34296   DOF  2
   INSTANCE: SHELL-1                                                                         
          FORCE     EQUILIB. ACCEPTED BASED ON SMALL RESIDUAL AND SMALL MAGNITUDE
           OF THE INCREMENT OF DISPLACEMENT

 AVERAGE MOMENT                     1.000E-07   TIME AVG. MOMENT      1.000E-07
 LARGEST SCALED RESIDUAL MOMENT     5.633E-07   AT NODE          2   DOF  6
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT     5.633E-07
 LARGEST INCREMENT OF ROTATION      2.012E-11   AT NODE      51980   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION     1.052E-11   AT NODE      24301   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.


 ***NOTE: THE SOLUTION APPEARS TO BE DIVERGING. CONVERGENCE IS JUDGED UNLIKELY.


  INCREMENT    18 STARTS. ATTEMPT NUMBER  3
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.6s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     1


 AVERAGE FORCE                      1.541E-04   TIME AVG. FORCE       1.317E-04
 LARGEST SCALED RESIDUAL FORCE      5.077E-07   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE      5.077E-07
 LARGEST INCREMENT OF DISP.        -6.550E-12   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -6.550E-12   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
          FORCE     EQUILIB. ACCEPTED BASED ON SMALL RESIDUAL AND SMALL MAGNITUDE
           OF THE INCREMENT OF DISPLACEMENT

 AVERAGE MOMENT                     1.000E-07   TIME AVG. MOMENT      1.000E-02
 LARGEST SCALED RESIDUAL MOMENT    -7.250E-07   AT NODE          2   DOF  5
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT    -7.250E-07
 LARGEST INCREMENT OF ROTATION     -8.668E-14   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION    -8.668E-14   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
          ALL ROTATION CORRECTIONS ARE ZERO
          ARC LENGTH INCREMENT MAY NOW INCREASE TO    1.500E-08

 ITERATION SUMMARY FOR THE INCREMENT:   1 TOTAL ITERATIONS, OF WHICH
   0 ARE SEVERE DISCONTINUITY ITERATIONS AND  1 ARE EQUILIBRIUM ITERATIONS.


                                INCREMENT    18 SUMMARY


     CURRENT LOAD PROPORTIONALITY FACTOR         1.9315E-04
     TOTAL ARC LENGTH   1.103E-02, INCREMENT OF ARC LENGTH   1.000E-08


  INCREMENT    19 STARTS. ATTEMPT NUMBER  1
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.6s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     1


 AVERAGE FORCE                      1.541E-04   TIME AVG. FORCE       1.329E-04
 LARGEST SCALED RESIDUAL FORCE      5.337E-07   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE      5.337E-07
 LARGEST INCREMENT OF DISP.        -9.824E-12   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -9.824E-12   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
          FORCE     EQUILIB. ACCEPTED BASED ON SMALL RESIDUAL AND SMALL MAGNITUDE
           OF THE INCREMENT OF DISPLACEMENT

 AVERAGE MOMENT                     1.000E-07   TIME AVG. MOMENT      1.000E-07
 LARGEST SCALED RESIDUAL MOMENT    -5.494E-07   AT NODE          2   DOF  5
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT    -5.494E-07
 LARGEST INCREMENT OF ROTATION     -1.300E-13   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION    -1.300E-13   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.7s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     2


 AVERAGE FORCE                      1.541E-04   TIME AVG. FORCE       1.329E-04
 LARGEST SCALED RESIDUAL FORCE      6.740E-07   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE      6.740E-07
 LARGEST INCREMENT OF DISP.        -1.470E-09   AT NODE        959   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -1.460E-09   AT NODE        959   DOF  1
   INSTANCE: SHELL-1                                                                         
          FORCE     EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.

 AVERAGE MOMENT                     1.000E-07   TIME AVG. MOMENT      1.000E-07
 LARGEST SCALED RESIDUAL MOMENT    -8.286E-07   AT NODE          2   DOF  6
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT    -8.286E-07
 LARGEST INCREMENT OF ROTATION      1.864E-11   AT NODE       3761   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION     1.854E-11   AT NODE       3761   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.6s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     3


 AVERAGE FORCE                      1.541E-04   TIME AVG. FORCE       1.329E-04
 LARGEST SCALED RESIDUAL FORCE     -5.384E-07   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE     -5.384E-07
 LARGEST INCREMENT OF DISP.        -1.470E-09   AT NODE        959   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -1.641E-11   AT NODE       2620   DOF  2
   INSTANCE: SHELL-1                                                                         
          FORCE     EQUILIB. ACCEPTED BASED ON SMALL RESIDUAL AND SMALL MAGNITUDE
           OF THE INCREMENT OF DISPLACEMENT

 AVERAGE MOMENT                     1.000E-07   TIME AVG. MOMENT      1.000E-07
 LARGEST SCALED RESIDUAL MOMENT     5.021E-07   AT NODE          2   DOF  5
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT     5.021E-07
 LARGEST INCREMENT OF ROTATION     -1.966E-11   AT NODE       2898   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION     7.149E-12   AT NODE      48371   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.6s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     4


 AVERAGE FORCE                      1.541E-04   TIME AVG. FORCE       1.329E-04
 LARGEST SCALED RESIDUAL FORCE      6.451E-07   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE      6.451E-07
 LARGEST INCREMENT OF DISP.        -1.470E-09   AT NODE        947   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -2.259E-11   AT NODE      31780   DOF  2
   INSTANCE: SHELL-1                                                                         
          FORCE     EQUILIB. ACCEPTED BASED ON SMALL RESIDUAL AND SMALL MAGNITUDE
           OF THE INCREMENT OF DISPLACEMENT

 AVERAGE MOMENT                     1.000E-07   TIME AVG. MOMENT      1.000E-07
 LARGEST SCALED RESIDUAL MOMENT     7.201E-07   AT NODE          2   DOF  6
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT     7.201E-07
 LARGEST INCREMENT OF ROTATION     -2.091E-11   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION     1.212E-11   AT NODE      24295   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.6s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     5


 AVERAGE FORCE                      1.541E-04   TIME AVG. FORCE       1.329E-04
 LARGEST SCALED RESIDUAL FORCE     -7.511E-07   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE     -7.511E-07
 LARGEST INCREMENT OF DISP.        -1.470E-09   AT NODE        959   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -1.934E-11   AT NODE      12528   DOF  2
   INSTANCE: SHELL-1                                                                         
          FORCE     EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.

 AVERAGE MOMENT                     1.000E-07   TIME AVG. MOMENT      1.000E-07
 LARGEST SCALED RESIDUAL MOMENT    -6.129E-07   AT NODE          2   DOF  6
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT    -6.129E-07
 LARGEST INCREMENT OF ROTATION     -2.268E-11   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION     1.625E-11   AT NODE      24296   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.


 ***NOTE: THE SOLUTION APPEARS TO BE DIVERGING. CONVERGENCE IS JUDGED UNLIKELY.


  INCREMENT    19 STARTS. ATTEMPT NUMBER  2
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.6s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     1


 AVERAGE FORCE                      1.541E-04   TIME AVG. FORCE       1.329E-04
 LARGEST SCALED RESIDUAL FORCE      5.337E-07   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE      5.337E-07
 LARGEST INCREMENT OF DISP.        -9.824E-12   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -9.824E-12   AT NODE         15   DOF  1
   INSTANCE: SHELL-1                                                                         
          FORCE     EQUILIB. ACCEPTED BASED ON SMALL RESIDUAL AND SMALL MAGNITUDE
           OF THE INCREMENT OF DISPLACEMENT

 AVERAGE MOMENT                     1.000E-07   TIME AVG. MOMENT      1.000E-07
 LARGEST SCALED RESIDUAL MOMENT    -5.494E-07   AT NODE          2   DOF  5
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT    -5.494E-07
 LARGEST INCREMENT OF ROTATION     -1.300E-13   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION    -1.300E-13   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.8s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     2


 AVERAGE FORCE                      1.541E-04   TIME AVG. FORCE       1.329E-04
 LARGEST SCALED RESIDUAL FORCE      6.740E-07   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE      6.740E-07
 LARGEST INCREMENT OF DISP.        -1.470E-09   AT NODE        959   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -1.460E-09   AT NODE        959   DOF  1
   INSTANCE: SHELL-1                                                                         
          FORCE     EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.

 AVERAGE MOMENT                     1.000E-07   TIME AVG. MOMENT      1.000E-07
 LARGEST SCALED RESIDUAL MOMENT    -8.286E-07   AT NODE          2   DOF  6
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT    -8.286E-07
 LARGEST INCREMENT OF ROTATION      1.864E-11   AT NODE       3761   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION     1.854E-11   AT NODE       3761   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.9s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     3


 AVERAGE FORCE                      1.541E-04   TIME AVG. FORCE       1.329E-04
 LARGEST SCALED RESIDUAL FORCE     -5.384E-07   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE     -5.384E-07
 LARGEST INCREMENT OF DISP.        -1.470E-09   AT NODE        959   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -1.641E-11   AT NODE       2620   DOF  2
   INSTANCE: SHELL-1                                                                         
          FORCE     EQUILIB. ACCEPTED BASED ON SMALL RESIDUAL AND SMALL MAGNITUDE
           OF THE INCREMENT OF DISPLACEMENT

 AVERAGE MOMENT                     1.000E-07   TIME AVG. MOMENT      1.000E-07
 LARGEST SCALED RESIDUAL MOMENT     5.021E-07   AT NODE          2   DOF  5
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT     5.021E-07
 LARGEST INCREMENT OF ROTATION     -1.966E-11   AT NODE       2898   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION     7.149E-12   AT NODE      48371   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.9s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     4


 AVERAGE FORCE                      1.541E-04   TIME AVG. FORCE       1.329E-04
 LARGEST SCALED RESIDUAL FORCE      6.451E-07   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE      6.451E-07
 LARGEST INCREMENT OF DISP.        -1.470E-09   AT NODE        947   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -2.259E-11   AT NODE      31780   DOF  2
   INSTANCE: SHELL-1                                                                         
          FORCE     EQUILIB. ACCEPTED BASED ON SMALL RESIDUAL AND SMALL MAGNITUDE
           OF THE INCREMENT OF DISPLACEMENT

 AVERAGE MOMENT                     1.000E-07   TIME AVG. MOMENT      1.000E-07
 LARGEST SCALED RESIDUAL MOMENT     7.201E-07   AT NODE          2   DOF  6
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT     7.201E-07
 LARGEST INCREMENT OF ROTATION     -2.091E-11   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION     1.212E-11   AT NODE      24295   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.
 
	SYMMETRIC PURE THREAD-BASED DIRECT SPARSE SOLVER RUNNING ON
 	1 HOST x 1 MPI RANK PER HOST x 1 THREAD PER RANK
        NUMBER OF EQUATIONS:  315996
        NUMBER OF RHS:        2
        NUMBER OF FLOPS:      5.835e+10
        SOLVER ELAPSED TIME:  1.9s

               CONVERGENCE CHECKS FOR EQUILIBRIUM ITERATION     5


 AVERAGE FORCE                      1.541E-04   TIME AVG. FORCE       1.329E-04
 LARGEST SCALED RESIDUAL FORCE     -7.510E-07   AT NODE          2   DOF  1
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL FORCE     -7.510E-07
 LARGEST INCREMENT OF DISP.        -1.470E-09   AT NODE        959   DOF  1
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO DISP.       -1.934E-11   AT NODE      12528   DOF  2
   INSTANCE: SHELL-1                                                                         
          FORCE     EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.

 AVERAGE MOMENT                     1.000E-07   TIME AVG. MOMENT      1.000E-07
 LARGEST SCALED RESIDUAL MOMENT    -7.304E-07   AT NODE          2   DOF  6
   INSTANCE:                                                                                 
  CORRESPONDING RESIDUAL MOMENT    -7.304E-07
 LARGEST INCREMENT OF ROTATION     -2.268E-11   AT NODE      27935   DOF  4
   INSTANCE: SHELL-1                                                                         
 LARGEST CORRECTION TO ROTATION     1.625E-11   AT NODE      24296   DOF  4
   INSTANCE: SHELL-1                                                                         
          MOMENT    EQUILIBRIUM NOT ACHIEVED WITHIN TOLERANCE.


 ***NOTE: THE SOLUTION APPEARS TO BE DIVERGING. CONVERGENCE IS JUDGED UNLIKELY.


 ***ERROR: TIME INCREMENT REQUIRED IS LESS THAN THE MINIMUM SPECIFIED

 ***ERROR: THE ANALYSIS HAS BEEN TERMINATED DUE TO PREVIOUS ERRORS. ALL OUTPUT 
           REQUESTS HAVE BEEN WRITTEN FOR THE LAST CONVERGED INCREMENT.



     ANALYSIS SUMMARY:
     TOTAL OF         19  INCREMENTS
                      19  CUTBACKS IN AUTOMATIC INCREMENTATION
                     127  ITERATIONS INCLUDING CONTACT ITERATIONS IF PRESENT
                     127  PASSES THROUGH THE EQUATION SOLVER OF WHICH 
                     127  INVOLVE MATRIX DECOMPOSITION, INCLUDING
                       0  DECOMPOSITION(S) OF THE MASS MATRIX
                       1  REORDERING OF EQUATIONS TO MINIMIZE WAVEFRONT
                       0  ADDITIONAL RESIDUAL EVALUATIONS FOR LINE SEARCHES
                       0  ADDITIONAL OPERATOR EVALUATIONS FOR LINE SEARCHES
                       0  WARNING MESSAGES DURING USER INPUT PROCESSING
                       0  WARNING MESSAGES DURING ANALYSIS
                       0  ANALYSIS WARNINGS ARE NUMERICAL PROBLEM MESSAGES
                       0  ANALYSIS WARNINGS ARE NEGATIVE EIGENVALUE MESSAGES
                       2  ERROR MESSAGES



     JOB TIME SUMMARY
       USER TIME (SEC)      =       6.E+02
       SYSTEM TIME (SEC)    =       5.E+01
       TOTAL CPU TIME (SEC) =       6.E+02
       WALLCLOCK TIME (SEC) =          595
       MEMORY PEAK (GB)     =            0
