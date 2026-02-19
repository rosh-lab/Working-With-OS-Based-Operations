#Program for removing a folders Hierarchy----we use os.removedirs()
#Syntax===>>os.removedirs("Root")
#RemoveFolderHierarchyEx1.
import os
try:
    os.removedirs("C:\\India\\Hyd\\Python\\rosh")
    print("Folder Hierarchy removed ---Verify")
except FileNotFoundError:
    print("Folder Hierarchy does not exist.")

