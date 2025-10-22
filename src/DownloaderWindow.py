from tkinter import *
from tkinter import filedialog
from tkinter.ttk import *

class DownloaderWindow:

    def __init__(self) -> None:
        window = Tk()  # making an instance of a window

        # window.geometry("400x600")
        window.title("mp3 downloader")

        # window.config(background="light blue")

        # url entry
        self.urlLabel = Label(window, text="URL : ")
        self.urlEntry = Entry(window)

        # tag info
        self.tagInfoLabel = Label(window, text="Don't be lazy !! Make sure to add the proper tags yourself!!")

        # choice between single video or playlist
        self.typeSelectionLabel = Label(window, text="This is a :")

        self.choice = IntVar()
        self.choices = ["Single video", "Playlist"]

        for i in range(len(self.choices)):
            choiceRadioButton = Radiobutton(window, text=self.choices[i], value=i, variable=self.choice)
            choiceRadioButton.grid(row=2, column=i + 1)

        # audio file tags
        self.artistLabel = Label(window, text="*Artist : ")
        self.artistEntry = Entry(window)

        self.titleLabel = Label(window, text="*Title : ")
        self.titleEntry = Entry(window)

        self.albumLabel = Label(window, text="*Album : ")
        self.albumEntry = Entry(window)

        # clear tags and filename
        self.clearTagsButton = Button(window, text="Clear tags", command=self.clearTagFields)

        # get filename from tags Artist - Title
        self.getFilenameFromTagsButton = Button(window, text="Get filename from tags", command=self.getFilenamefromTags)

        # filename
        self.filenameLabel = Label(window, text="*Filename : ")
        self.filenameEntry = Entry(window)

        # download location
        self.locationLabel = Label(window, text="**Location : ")
        self.locationEntry = Entry(window)

        self.searchForDirectoryButton = Button(window, text="Files", command=self.openDirectorySearch)

        # info labels, download button, and progress bar
        self.infoLabel1 = Label(window, text="* Ignored when \ndownloading a playlist.")

        self.downloadButton = Button(window, text="Download !!", command=self.Download)

        self.infoLabel2 = Label(window, text="**Please make sure \nto set a download location.")

        # grid layout
        self.urlLabel.grid(row=1, column=0)
        self.urlEntry.grid(row=1, column=1, columnspan=2)
        self.typeSelectionLabel.grid(row=2, column=0)
        self.tagInfoLabel.grid(row=3, column=0, columnspan=2)
        self.artistLabel.grid(row=4, column=0)
        self.artistEntry.grid(row=4, column=1)
        self.titleLabel.grid(row=5, column=0)
        self.titleEntry.grid(row=5, column=1)
        self.albumLabel.grid(row=6, column=0)
        self.albumEntry.grid(row=6, column=1)
        self.clearTagsButton.grid(row=5, column=2)
        self.getFilenameFromTagsButton.grid(row=7, column=0)
        self.filenameLabel.grid(row=8, column=0)
        self.filenameEntry.grid(row=8, column=1)
        self.locationLabel.grid(row=9, column=0)
        self.locationEntry.grid(row=9, column=1)
        self.searchForDirectoryButton.grid(row=9, column=2)
        self.infoLabel1.grid(row=10, column=0)
        self.downloadButton.grid(row=10, column=1)
        self.infoLabel2.grid(row=11, column=0)

        window.mainloop()  # placing the window

    def clearTagFields(self):
        self.artistEntry.delete(0, END)
        self.titleEntry.delete(0, END)
        self.albumEntry.delete(0, END)

    def getFilenamefromTags(self):
        name = self.artistEntry.get() + " - " + self.titleEntry.get()
        self.filenameEntry.delete(0, END)
        self.filenameEntry.insert(0, name)

    def openDirectorySearch(self):
        filepath = filedialog.askdirectory()
        self.locationEntry.delete(0, END)
        self.locationEntry.insert(0, filepath)

    def Download():
        pass