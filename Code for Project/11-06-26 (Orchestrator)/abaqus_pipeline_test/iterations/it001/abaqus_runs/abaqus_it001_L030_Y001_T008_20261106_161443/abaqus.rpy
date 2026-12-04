# -*- coding: mbcs -*-
#
# Abaqus/CAE Release 2026 replay file
# Internal Version: 2025_09_23-07.43.03 RELr428 206049
# Run by fbenazzo on Fri Nov  6 16:14:45 2026
#

# from driverUtils import executeOnCaeGraphicsStartup
# executeOnCaeGraphicsStartup()
#: Executing "onCaeGraphicsStartup()" in the site directory ...
from abaqus import *
from abaqusConstants import *
session.Viewport(name='Viewport: 1', origin=(1.11979, 1.12269), width=164.833, 
    height=111.37)
session.viewports['Viewport: 1'].makeCurrent()
from driverUtils import executeOnCaeStartup
executeOnCaeStartup()
execfile('abaqus_it001_L030_Y001_T008.py', __main__.__dict__)
#: The model "ShellModel" has been created.
#: The model database has been saved to "C:\Users\fbenazzo\Desktop\ME295\BenazzoVenkatadri_ThinShellSims\Code for Project\11-06-26 (Orchestrator)\abaqus_pipeline_test\iterations\it001\abaqus_runs\abaqus_it001_L030_Y001_T008_20261106_161443\it001_L030_Y001_T008_S4R_2p2mm.cae".
#* OdbError: Cannot open file 
#* C:/Users/fbenazzo/Desktop/ME295/BenazzoVenkatadri_ThinShellSims/Code for 
#* Project/11-06-26 
#* (Orchestrator)/abaqus_pipeline_test/iterations/it001/abaqus_runs/abaqus_it001_L030_Y001_T008_20261106_161443/it001_L030_Y001_T008_S4R_2p2mm.odb. 
#* *** ERROR: No such file: 
#* C:/Users/fbenazzo/Desktop/ME295/BenazzoVenkatadri_ThinShellSims/Code for 
#* Project/11-06-26 
#* (Orchestrator)/abaqus_pipeline_test/iterations/it001/abaqus_runs/abaqus_it001_L030_Y001_T008_20261106_161443/it001_L030_Y001_T008_S4R_2p2mm.odb.
#* File "abaqus_it001_L030_Y001_T008.py", line 10685, in <module>
#*     odb = openOdb(JOB + '.odb', readOnly=True)
