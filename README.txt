A simple youtube downloader that allows you to edit the video tags before 
downloading.

IMPORTANT : This program uses yt-dlp. Google beeing the """NICE PEOPLE""" 
they are, often mess with youtue's api to prevent such tools from downloading
videos. In such cases the fine folks that make yt-dlp quickly patch it.

To make sure this program can work run the following commands :

1)source .venv/bin/activate
2)pip install --upgrade yt-dlp (it is already downloaded in the venv but it may need to be updated)

Then everything should work fine.

By default it will download to ~/Downloads (yes, it is made with linux users in mind)

When downloading playlists, they will be downloaded in a folder inside the specified location
with the name of the playlist. In the future downloading playlists may be unstable.

Have fun and enjoy taking control of your music!