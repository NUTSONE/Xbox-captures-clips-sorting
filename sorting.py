import re
import os 
import shutil
import tkinter
from tkinter import filedialog, messagebox
from tkinter import Tk
tkinter.Tk().withdraw()

path = tkinter.filedialog.askdirectory()

files = os.listdir(path)

pattern = re.compile(r"^(.*?) \d{4}-\d{2}-\d{2}")

count = 0
for file in files:
   match = pattern.search(file)

   if match:
        gameName = match.group(1).strip()

        inPath = os.path.join(path, gameName)

        if not os.path.exists(inPath):
            os.mkdir(inPath)

        srcPath = os.path.join(path, file)
        try:
            shutil.move(srcPath,inPath)
            count+=1
        except Exception as e:
            messagebox.showerror("Error", "Something went wrong")

string = f"Moved {count} Files"
messagebox.showinfo("Success",string)