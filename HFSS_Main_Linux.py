import os
import sys
installPath = "C:\Program Files\AnsysEM\\v221\Win64" # Location of HFSS installation
pluginLoc = "C:\Program Files\AnsysEM\\v221\Win64\PythonFiles\DesktopPlugin" # Location of ScriptEnv.py file
sys.path.append(installPath)
sys.path.append(pluginLoc)
import ScriptEnv
import csv
import HfssScriptUtil as hfss

# read file of parameters
paramFileName = 'OptimValues.csv'
# print('Reading parameters paramFile: ' + paramFileName)
# open csv paramFile for
paramFile = open(paramFileName)
csvreader = csv.reader(paramFile)
# read header for variables and 2nd row for values to use
header = next(csvreader)
vals = next(csvreader)
paramFile.close()

ScriptEnv.Initialize("Ansoft.ElectronicsDesktop")
oDesktop.RestoreWindow()
oDesktop.OpenProject("/bwrcq/C/muppala-beam/HFSS/HFSS-MATLAB-Optimization-Linux/U_Slot_Patch_Antenna.aedt")
oProject = oDesktop.SetActiveProject("U_Slot_Patch_Antenna")
oDesign = oProject.SetActiveDesign("USlotPatch")
oDesign.ChangeProperty(
	[
		"NAME:AllTabs",
		[
			"NAME:LocalVariableTab",
			[
				"NAME:PropServers", 
				"LocalVariables"
			],
			[
				"NAME:ChangedProps",
				[
					"NAME:SlotW",
					"Value:="		, str(vals[1]) + "mm"
				]
			]
		]
	])
oDesign.ChangeProperty(
	[
		"NAME:AllTabs",
		[
			"NAME:LocalVariableTab",
			[
				"NAME:PropServers", 
				"LocalVariables"
			],
			[
				"NAME:ChangedProps",
				[
					"NAME:SlotL",
					"Value:="		, str(vals[2]) + "mm"
				]
			]
		]
	])
oDesign.ChangeProperty(
	[
		"NAME:AllTabs",
		[
			"NAME:LocalVariableTab",
			[
				"NAME:PropServers", 
				"LocalVariables"
			],
			[
				"NAME:ChangedProps",
				[
					"NAME:SlotY",
					"Value:="		, str(vals[3]) + "mm"
				]
			]
		]
	])
oDesign.ChangeProperty(
	[
		"NAME:AllTabs",
		[
			"NAME:LocalVariableTab",
			[
				"NAME:PropServers", 
				"LocalVariables"
			],
			[
				"NAME:ChangedProps",
				[
					"NAME:SlotThickness",
					"Value:="		, str(vals[4]) + "mm"
				]
			]
		]
	])
oDesign.ChangeProperty(
	[
		"NAME:AllTabs",
		[
			"NAME:LocalVariableTab",
			[
				"NAME:PropServers", 
				"LocalVariables"
			],
			[
				"NAME:ChangedProps",
				[
					"NAME:PatchW",
					"Value:="		, str(vals[5]) + "mm"
				]
			]
		]
	])
oDesign.ChangeProperty(
	[
		"NAME:AllTabs",
		[
			"NAME:LocalVariableTab",
			[
				"NAME:PropServers", 
				"LocalVariables"
			],
			[
				"NAME:ChangedProps",
				[
					"NAME:PatchL",
					"Value:="		, str(vals[6]) + "mm"
				]
			]
		]
	])
oDesign.ChangeProperty(
	[
		"NAME:AllTabs",
		[
			"NAME:LocalVariableTab",
			[
				"NAME:PropServers", 
				"LocalVariables"
			],
			[
				"NAME:ChangedProps",
				[
					"NAME:FeedY",
					"Value:="		, str(vals[7]) + "mm"
				]
			]
		]
	])
oProject.Save()
oDesign.AnalyzeAll()
oModule = oDesign.GetModule("ReportSetup")
oModule.ExportToFile("SParams", "/bwrcq/C/muppala-beam/HFSS/HFSS-MATLAB-Optimization-Linux/Sparams.csv", False)
oDesign.DeleteFullVariation("All", False)


