from tkinter import *
from tkinter import filedialog
from tkinter.ttk import *
from pytube import YouTube
from pydub import AudioSegment
from mutagen.easyid3 import EasyID3
import os

#functions for the buttons
def clearTagFields():
    artistEntry.delete(0, END)
    titleEntry.delete(0,END)
    albumEntry.delete(0, END)

def getFilenamefromTags():
    name = artistEntry.get() + " - " + titleEntry.get()
    filenameEntry.delete(0, END)
    filenameEntry.insert(0, name)

def openDirectorySearch():
    filepath = filedialog.askdirectory()
    locationEntry.insert(0,filepath)

def download():
    print(choice.get())

window = Tk()#making an instance of a window

#window.geometry("400x600")
window.title("mp3 downloader")

#window.config(background="light blue")

#url entry
urlLabel = Label(window, text="URL : ")
urlEntry = Entry(window)

#tag info
tagInfoLabel = Label(window, text="Blank tag fields will be filled \nwith info from the video \n(or \"unknown\")")

#choice between single video or playlist
typeSelectionLabel = Label(window, text="This is a :")


choice = IntVar()

choices = ["Single video", "Playlist"]

for i in range (len(choices)):
    choiceRadioButton = Radiobutton(window, text=choices[i], value=i, variable=choice)
    choiceRadioButton.grid(row=2, column=i+1)

#audio file tags
artistlabel = Label(window, text="*Artist : ")
artistEntry = Entry(window)

titleLabel = Label(window, text="*Title : ")
titleEntry = Entry(window)

albumLabel = Label(window, text="*Album : ")
albumEntry = Entry(window)


#clear tags and filename
clearTagsButton = Button(window, text="Clear tags", command=clearTagFields)


#get filename from tags Artist - Title
getFilenameFromTagsButton = Button(window, text="Get filename from tags", command=getFilenamefromTags)

#filename
filenameLabel = Label(window, text="*Filename : ")
filenameEntry = Entry(window)

#download location
locationlabel = Label(window, text="**Location : ")
locationEntry = Entry(window)

searchForDirectoryButton = Button(window, text="Files", command=openDirectorySearch)

#info labels, download button and progressbar
infolabel1 = Label(window, text="* Ignored when \ndownloading a playlist.")

downloadButton = Button(window, text="Download !!", command=download)

infolabel2 = Label(window, text="**Default download location \nis your Downloads folder.")

bar = Progressbar(window, orient=HORIZONTAL)

#grid layout
urlLabel.grid(row=1, column=0)
urlEntry.grid(row=1, column=1)
typeSelectionLabel.grid(row=2, column=0)
tagInfoLabel.grid(row =3, column=0)
artistlabel.grid(row=4, column=0)
artistEntry.grid(row=4, column=1)
titleLabel.grid(row=5, column=0)
titleEntry.grid(row=5, column=1)
albumLabel.grid(row=6, column=0)
albumEntry.grid(row=6, column=1)
clearTagsButton.grid(row=5, column=2)
getFilenameFromTagsButton.grid(row=7, column=0)
filenameLabel.grid(row=8, column=0)
filenameEntry.grid(row=8, column=1)
locationlabel.grid(row=9, column=0)
locationEntry.grid(row=9, column=1)
searchForDirectoryButton.grid(row=9, column=2)
infolabel1.grid(row=10, column=0)
downloadButton.grid(row=10, column=1)
infolabel2.grid(row=11, column=0)
bar.grid(row=11, column=1)

window.mainloop()#placing the window

