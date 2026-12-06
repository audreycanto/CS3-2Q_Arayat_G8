"""Louise Audreana B. Canto"""

from Vince import Music
from Raiden import MusicPlaylist

def main():
    playlist = MusicPlaylist()
    
    while True:
        print("-" * 58)
        action = input("What would you like to do? (add/get/get all/removeBy/exit): ").strip().lower()

        if action == "add":
            title = input("Enter title: ")
            artist = input("Enter artist: ")
            album = input("Enter album: ")
            duration = input("Enter duration: ")
            genre = input("Enter genre: ")
            music = Music(title,artist,album,duration,genre)
            playlist.add(music)
            print(f"Added: {music}!")
        
        elif action == "get":
            title = input("Enter title to search: ").strip()
            search = playlist.getByTitle(title)
            if search:
                print(f"Title: {search}")
                print(f"Album: {search.album}")
                print(f"Duration: {search.duration}")
                print(f"Genre: {search.genre}")
            else:
                print("Song is not logged in the playlist.")
   
        elif action == "get all":
            songs = playlist.getAll()
            if songs:
                for song in songs:
                    print(song)
            else:
                print("No songs are in the playlist.")
                    
        elif action == "removeby":
            title = input("Enter title: ").strip()
            removedsong = playlist.removeByTitle(title)
            if removedsong:
                print(f"Removed: {removedsong}")
            else:
                print("Song is not logged in the playlist.")

        elif action == "exit":
            break
        else:
            print("Please select a proper option.")
main()

