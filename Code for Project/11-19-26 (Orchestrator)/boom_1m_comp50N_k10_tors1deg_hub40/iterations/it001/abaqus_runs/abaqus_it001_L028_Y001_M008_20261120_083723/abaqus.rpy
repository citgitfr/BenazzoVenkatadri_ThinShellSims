# -*- coding: mbcs -*-
#
# Abaqus/CAE Release 2026 replay file
# Internal Version: 2025_09_23-07.43.03 RELr428 206049
# Run by fbenazzo on Fri Nov 20 08:37:27 2026
#

# from driverUtils import executeOnCaeGraphicsStartup
# executeOnCaeGraphicsStartup()
#: Executing "onCaeGraphicsStartup()" in the site directory ...
from abaqus import *
from abaqusConstants import *
session.Viewport(name='Viewport: 1', origin=(1.32552, 1.32407), width=195.117, 
    height=131.348)
session.viewports['Viewport: 1'].makeCurrent()
from driverUtils import executeOnCaeStartup
executeOnCaeStartup()
execfile('abaqus_it001_L028_Y001_M008.py', __main__.__dict__)
#: The model "ShellModel" has been created.
#: The model database has been saved to "C:\Users\fbenazzo\Desktop\ME295\BenazzoVenkatadri_ThinShellSims\Code for Project\11-19-26 (Orchestrator)\boom_1m_comp50N_k10_tors1deg_hub40\iterations\it001\abaqus_runs\abaqus_it001_L028_Y001_M008_20261120_083723\it001_L028_Y001_M008_S4R_2p2mm.cae".
#* OdbError: Cannot open file 
#* C:/Users/fbenazzo/Desktop/ME295/BenazzoVenkatadri_ThinShellSims/Code for 
#* Project/11-19-26 
#* (Orchestrator)/boom_1m_comp50N_k10_tors1deg_hub40/iterations/it001/abaqus_runs/abaqus_it001_L028_Y001_M008_20261120_083723/it001_L028_Y001_M008_S4R_2p2mm.odb. 
#* *** ERROR: No such file: 
#* C:/Users/fbenazzo/Desktop/ME295/BenazzoVenkatadri_ThinShellSims/Code for 
#* Project/11-19-26 
#* (Orchestrator)/boom_1m_comp50N_k10_tors1deg_hub40/iterations/it001/abaqus_runs/abaqus_it001_L028_Y001_M008_20261120_083723/it001_L028_Y001_M008_S4R_2p2mm.odb.
#* File "abaqus_it001_L028_Y001_M008.py", line 11577, in <module>
#*     odb = openOdb(JOB + '.odb', readOnly=True)
