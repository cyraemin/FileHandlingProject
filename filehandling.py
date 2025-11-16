from pathlib import Path
import os
def readfileandfolder():
    path=Path('')
    items=list(path.rglob('*'))
    for i, items in enumerate(items):
               print(f"{i+1}: {items}")

def createfile():
    try:
          readfileandfolder()
          name=input("Enter the name of the file:- ")
          p=Path(name)
          if not p.exists():
                 with open(p,"w") as fs:
                     data=input("Enter the data:- ")
                     fs.write(data)
                     print(f"File created!")
          else:
             print("File doesnt exist")
    except Exception as err:
         print(f"An error occured as {err}")

def readfile():
    try:
            readfileandfolder()
            name=input("Enter the name of file that you want to read")
            p=Path(name)
            if p.exists() and p.is_file():
                  with open(p,"r") as fs:
                        data=fs.read()
                        print(data)
                        print("Read.")  
            else:
                  print("File does not exist")  
    except Exception as err:
        print(f"An error occured as {err}")

def updatefile():
      try:
            readfileandfolder()
            name=input("Enter the name of file you want to update")
            p=Path(name)
            if p.exists() and p.is_file():
                  print("Enter 1 for changing file name:- ")
                  print("Enter 2 for overwriting:- ")
                  print("Enter 3 for appending:- ")
                  res=int(input("Enter your choice:- "))
                  if res==1:
                        name2=input("Enter new name")
                        p2=Path(name2)
                        p.rename(p2)
                  if res==2:
                        with open(p,"w") as fs:
                              data=input("Overwrite:- ")
                              fs.write(data)
                  if res==3:
                        with open(p,"a") as fs:
                              data=input("Add what you want:- ")
                              fs.write(" "+data)
      except Exception as err:
              print(f"An error occured as {err}")

def deletefile():
      try:
            readfileandfolder()
            name=input("Enter the name of file that you want to delete:- ")
            p=Path(name)
            if p.exists() and p.is_file():
                  os.remove(name)
                  print("File deleted!")
            else:
                  print("File doesnt exist")
      except Exception as err:
            print(f"An error occured as {err}")

print("1 for creating a file")
print("2 for reading a file")
print("3 for updating a file")
print("4 for deleting a file")
check=int(input("Enter your choice:- "))
if check==1:
      createfile()
if check==2:
      readfile()
if check==3:
      updatefile()
if check==4:
      deletefile()
      
      
                              

            
             
                