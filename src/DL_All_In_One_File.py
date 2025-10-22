from tkinter import *
from tkinter import filedialog
from tkinter.ttk import *

import yt_dlp
import os

#make all this more object oriented

#functions for the buttons

def downloadSingleFile(youtube_link, output_location, artist, title, album, filename):
    
    ydl_opts = {
    'format': 'bestaudio/best',
    'noplaylist' : False,
    'sleep_interval': [2, 5],
    'user_agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) '
                  'AppleWebKit/537.36 (KHTML, like Gecko) '
                  'Chrome/114.0.0.0 Safari/537.36',
    'cookiefile': 'cookies.txt',
    'postprocessors': [
        {
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        },
        {
            'key': 'FFmpegMetadata',
        }
    ],
    'outtmpl' : os.path.join(output_location, filename) + '.%(ext)s',  # Output filename template
    'postprocessor_args': [
        '-metadata', f'artist={artist}',
        '-metadata', f'title={title}',
        '-metadata', f'album={album}',
    ],
}

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([youtube_link])

def downloadPlaylist(playlist_link, output_location):
    # Define options for yt-dlp
    ydl_opts = {
        'outtmpl': f'{output_location}/%(playlist_title)s/%(title)s.%(ext)s',  # Save each video in a folder named after the playlist
        'format': 'bestaudio/best',  # Download best video or audio available
        'noplaylist': False,
             'postprocessors': [
        {
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        },
        {
            'key': 'FFmpegMetadata',
        }
    ]
    }

    # Download the playlist
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([playlist_link])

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
    locationEntry.delete(0, END)
    locationEntry.insert(0,filepath)

def download():
    if(urlEntry.get() != ""):
        if(choice.get() ==  0):
            artist = "unknown"
            title = "unknown"
            album = "unknown"
            filename = "filename"

            if(artistEntry.get() != ""):
                artist = artistEntry.get()

            if(titleEntry.get() != ""):
                title = titleEntry.get()
            
            if(albumEntry.get() != ""):
                album = albumEntry.get()

            downloadSingleFile(urlEntry.get(), locationEntry.get(), artist, title, album, filenameEntry.get())
        else :
            downloadPlaylist(urlEntry.get(), locationEntry.get())

            

window = Tk()#making an instance of a window

#window.geometry("400x600")
window.title("mp3 downloader")

#window.config(background="light blue")

#url entry
urlLabel = Label(window, text="URL : ")
urlEntry = Entry(window)

#tag info
tagInfoLabel = Label(window, text="Don't be lazy !! Make sure to add the proper tags yourself!!")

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
var = StringVar(value="~/Downloads")  
locationEntry = Entry(window, textvariable=var)

searchForDirectoryButton = Button(window, text="Files", command=openDirectorySearch)

#info labels, download button and progressbar
infolabel1 = Label(window, text="* Ignored when \ndownloading a playlist.")

downloadButton = Button(window, text="Download !!", command=download)

infolabel2 = Label(window, text="**Please make sure \nto set a download location.")

#grid layout
urlLabel.grid(row=1, column=0)
urlEntry.grid(row=1, column=1)
typeSelectionLabel.grid(row=2, column=0)
tagInfoLabel.grid(row =3, column=0, columnspan=2)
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

window.mainloop()#placing the window