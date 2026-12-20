import os 
from platform import system
from shutil import move 

#gets the users operating system
userOS = system()

#determines path based on OS
if(userOS == "Linux"):
    #desktop on linux
    desktop = os.path.join(os.path.join(os.path.expanduser('~')), 'Desktop') 
elif(userOS == "Windows"):
    #desktop on windows 
    desktop = os.path.join(os.path.join(os.environ['USERPROFILE']), 'Desktop') 


#list items in the desktop
desktopItems = os.listdir(desktop)

#Determines folders for the file extensions
sortingRules = {
    "Documents": [".txt",".md",".pdf"],
    "Images": [".png", ".jpeg", ".svg"],
    "Programming": [".py", ".js", ".html", ".css"],
    "Data": [".json", ".csv", ".xml", ".yml"],
    "Configuration": [".ini"],
    "Logs": [".log"],
    "Videos": [".mp4", ".mov"]
}


#if folder doesnt exist, create it
for folder in sortingRules:
    newFolder = os.path.join(desktop, folder)
    if not os.path.exists(newFolder):
        os.mkdir(newFolder)

#for each item in the desktop, if its a file, move it to its sorted folder
for item in desktopItems:
    #if the item is a folder/directory
    currentFile = os.path.join(desktop, item) 
    if(os.path.isdir(currentFile)):
        continue
    ext = os.path.splitext(currentFile)[-1].lower()

    #for each item in the dictionary, if the extension matches, move it
    for name, listOfExt in sortingRules.items():
        if ext in listOfExt:
            destination = os.path.join(desktop, name)
            move(currentFile, destination)
