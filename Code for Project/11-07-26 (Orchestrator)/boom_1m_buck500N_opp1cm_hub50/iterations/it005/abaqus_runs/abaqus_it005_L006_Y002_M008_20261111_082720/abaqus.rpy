# -*- coding: mbcs -*-
#
# Abaqus/CAE Release 2026 replay file
# Internal Version: 2025_09_23-07.43.03 RELr428 206049
# Run by fbenazzo on Wed Nov 11 08:27:27 2026
#

# from driverUtils import executeOnCaeGraphicsStartup
# executeOnCaeGraphicsStartup()
#: Executing "onCaeGraphicsStartup()" in the site directory ...
from abaqus import *
from abaqusConstants import *
session.Viewport(name='Viewport: 1', origin=(1.3724, 1.37037), width=202.017, 
    height=135.941)
session.viewports['Viewport: 1'].makeCurrent()
from driverUtils import executeOnCaeStartup
executeOnCaeStartup()
execfile('abaqus_it005_L006_Y002_M008.py', __main__.__dict__)
#: The model "ShellModel" has been created.
#: The model database has been saved to "C:\Users\fbenazzo\Desktop\ME295\BenazzoVenkatadri_ThinShellSims\Code for Project\11-07-26 (Orchestrator)\boom_1m_buck500N_opp1cm_hub50\iterations\it005\abaqus_runs\abaqus_it005_L006_Y002_M008_20261111_082720\it005_L006_Y002_M008_S4R_2p2mm.cae".
#: Model: C:/Users/fbenazzo/Desktop/ME295/BenazzoVenkatadri_ThinShellSims/Code for Project/11-07-26 (Orchestrator)/boom_1m_buck500N_opp1cm_hub50/iterations/it005/abaqus_runs/abaqus_it005_L006_Y002_M008_20261111_082720/it005_L006_Y002_M008_S4R_2p2mm.odb
#: Number of Assemblies:         1
#: Number of Assembly instances: 0
#: Number of Part instances:     1
#: Number of Meshes:             2
#: Number of Element Sets:       3
#: Number of Node Sets:          9
#: Number of Steps:              1
print('RT script done')
#: RT script done
