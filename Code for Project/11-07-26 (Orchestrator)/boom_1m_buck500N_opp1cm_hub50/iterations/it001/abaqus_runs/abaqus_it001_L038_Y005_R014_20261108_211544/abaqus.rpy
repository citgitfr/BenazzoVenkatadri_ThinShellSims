# -*- coding: mbcs -*-
#
# Abaqus/CAE Release 2026 replay file
# Internal Version: 2025_09_23-07.43.03 RELr428 206049
# Run by fbenazzo on Sun Nov  8 21:15:52 2026
#

# from driverUtils import executeOnCaeGraphicsStartup
# executeOnCaeGraphicsStartup()
#: Executing "onCaeGraphicsStartup()" in the site directory ...
from abaqus import *
from abaqusConstants import *
session.Viewport(name='Viewport: 1', origin=(1.21289, 1.18403), width=178.538, 
    height=117.456)
session.viewports['Viewport: 1'].makeCurrent()
from driverUtils import executeOnCaeStartup
executeOnCaeStartup()
execfile('abaqus_it001_L038_Y005_R014.py', __main__.__dict__)
#: The model "ShellModel" has been created.
#: The model database has been saved to "C:\Users\fbenazzo\Desktop\ME295\BenazzoVenkatadri_ThinShellSims\Code for Project\11-07-26 (Orchestrator)\boom_1m_buck500N_opp1cm_hub50\iterations\it001\abaqus_runs\abaqus_it001_L038_Y005_R014_20261108_211544\it001_L038_Y005_R014_S4R_5mm.cae".
#: Model: C:/Users/fbenazzo/Desktop/ME295/BenazzoVenkatadri_ThinShellSims/Code for Project/11-07-26 (Orchestrator)/boom_1m_buck500N_opp1cm_hub50/iterations/it001/abaqus_runs/abaqus_it001_L038_Y005_R014_20261108_211544/it001_L038_Y005_R014_S4R_5mm.odb
#: Number of Assemblies:         1
#: Number of Assembly instances: 0
#: Number of Part instances:     1
#: Number of Meshes:             2
#: Number of Element Sets:       1
#: Number of Node Sets:          7
#: Number of Steps:              1
print('RT script done')
#: RT script done
