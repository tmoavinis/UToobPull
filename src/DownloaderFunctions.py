from pytube import YouTube
from pydub import AudioSegment
from mutagen.easyid3 import EasyID3
import os

def downloadSingleFile(youtube_link, output_location, artist, title, album, filename):
    try:
        # Step 1: Download the audio from YouTube
        yt = YouTube(youtube_link)
        stream = yt.streams.filter(only_audio=True).first()
        
        # Download the audio stream
        temp_filename = os.path.join(output_location, "temp_audio.mp4")
        stream.download(output_path=output_location, filename="temp_audio.mp4")

        # Step 2: Convert the downloaded file to MP3 using pydub
        audio = AudioSegment.from_file(temp_filename)
        mp3_path = os.path.join(output_location, filename)

        # Export audio as mp3
        audio.export(mp3_path, format="mp3")
        
        # Step 3: Apply metadata tags using mutagen
        audio_file = EasyID3(mp3_path)
        audio_file['artist'] = artist
        audio_file['title'] = title
        audio_file['album'] = album
        audio_file.save()

        # Step 4: Clean up temporary files
        os.remove(temp_filename)

        print(f"Download complete: {mp3_path}")

    except Exception as e:
        print(f"An error occurred: {e}")

from pytube import Playlist
from pydub import AudioSegment
import os

def downloadPlaylsit(playlist_link, output_location):
    try:
        # Create a Playlist object
        playlist = Playlist(playlist_link)

        #print(f'Downloading playlist: {playlist.title}')
        #print(f'Total videos in playlist: {len(playlist.video_urls)}')

        # Ensure the output directory exists
        if not os.path.exists(output_location):
            os.makedirs(output_location)

        # Loop through all the videos in the playlist
        for video in playlist.videos:
            print(f'Downloading audio for: {video.title}')
            
            # Download the audio stream
            audio_stream = video.streams.filter(only_audio=True).first()
            temp_audio_path = os.path.join(output_location, f"{video.title}.mp4")
            audio_stream.download(output_path=output_location, filename=f"{video.title}.mp4")
            
            # Convert to MP3
            mp3_path = os.path.join(output_location, f"{video.title}.mp3")
            audio = AudioSegment.from_file(temp_audio_path)
            audio.export(mp3_path, format="mp3")

            # Remove the temporary mp4 file
            os.remove(temp_audio_path)

            print(f'{video.title} has been downloaded as MP3.\n')

        print("Playlist audio download complete.")

    except Exception as e:
        print(f"An error occurred: {e}")