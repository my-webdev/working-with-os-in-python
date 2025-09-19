#python 3
import os

# check if file/dir exists else create file
if os.path.exists("PythonProjects"):
    print("file or dir exist no need to create one! ")
else :
    os.mkdir("PythonProjects")
    print("folder created.......... ")


#  dir path
print("Parth to ...",os.getcwd())


