# -*- coding: mbcs -*-
#
# Abaqus/CAE Release 2026 replay file
# Internal Version: 2025_09_23-07.43.03 RELr428 206049
# Run by fbenazzo on Sat Nov  7 01:18:58 2026
#

# from driverUtils import executeOnCaeGraphicsStartup
# executeOnCaeGraphicsStartup()
#: Executing "onCaeGraphicsStartup()" in the site directory ...
from abaqus import *
from abaqusConstants import *
session.Viewport(name='Viewport: 1', origin=(1.32292, 1.32407), width=194.733, 
    height=131.348)
session.viewports['Viewport: 1'].makeCurrent()
from driverUtils import executeOnCaeStartup
executeOnCaeStartup()
execfile('abaqus_it013_L021_Y006_T014.py', __main__.__dict__)
#: The model "ShellModel" has been created.
#: The model database has been saved to "C:\Users\fbenazzo\Desktop\ME295\BenazzoVenkatadri_ThinShellSims\Code for Project\11-06-26 (Orchestrator)\ts_1m_buck5N_opp2cm_hub40\iterations\it013\abaqus_runs\abaqus_it013_L021_Y006_T014_20261107_011850\it013_L021_Y006_T014_S4R_5mm.cae".
#: Model: C:/Users/fbenazzo/Desktop/ME295/BenazzoVenkatadri_ThinShellSims/Code for Project/11-06-26 (Orchestrator)/ts_1m_buck5N_opp2cm_hub40/iterations/it013/abaqus_runs/abaqus_it013_L021_Y006_T014_20261107_011850/it013_L021_Y006_T014_S4R_5mm.odb
#: Number of Assemblies:         1
#: Number of Assembly instances: 0
#: Number of Part instances:     1
#: Number of Meshes:             2
#: Number of Element Sets:       1
#: Number of Node Sets:          7
#: Number of Steps:              1
print('RT script done')
#: RT script done
