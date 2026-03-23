import random

class Song:
    def __init__(self, title, artistName, releaseYear):
        self.title = title
        self.artistName = artistName
        self.releaseYear = releaseYear

    def display_info(self):
        print(f"Song Title: {self.title}")
        print(f"Artist: {self.artistName}")
        print(f"Year: {self.releaseYear}")
        print("-" * 30)


class Album:
    def __init__(self, title, artistName, releaseYear):
        self.title = title
        self.artistName = artistName
        self.releaseYear = releaseYear
        self.songs = [] 

    def add_song(self, title, releaseYear):
        new_song = Song(title, self.artistName, releaseYear)
        self.songs.append(new_song)

    def display_info(self):
        print(f"Album Title: {self.title}")
        print(f"Artist: {self.artistName}")
        print(f"Year: {self.releaseYear}")
        print("Songs:")
        for song in self.songs:
            print(f" - {song.title} ({song.releaseYear})")
            print()


class Artist:
    def __init__(self, artistName, dob, country):
        self.name = artistName
        self.dob = dob
        self.country = country
        self.albums = []
        self.songs = []

    def add_album(self, album):
        self.albums.append(album)

    def add_song(self, song):
        self.songs.append(song)

    def display_info(self):
        print(f"Artist: {self.name}")
        print(f"Date of Birth: {self.dob}")
        print(f"Country: {self.country}")

        print("Albums:")
        for album in self.albums:
            print(f" - {album.title} ({album.releaseYear})")

        print("Songs:")
        for song in self.songs:
            print(f" - {song.title} ({song.releaseYear})")

class Playlist:
    def __init__(self, title):
        self.title = title
        self.songs = []

    def add_song(self, song):
        self.songs.append(song)

    def display_info(self):
        print(f"Playlist: {self.title}")
        print("Songs:")
        for song in self.songs:
            print(f" - {song.title} by {song.artistName} ({song.releaseYear})")

    def print_all_songs(self):
        print(f"All Songs from {self.title}:")
        for song in self.songs:
            print(f"{song.title} by {song.artistName} ({song.releaseYear})")

    def sort_playlist(self, order='ASC'):
        if order == 'ASC':
            self.songs.sort(key=lambda s: s.title.lower())
        elif order == 'DES':
            self.songs.sort(key=lambda s: s.title.lower(), reverse=True)
        else:
            print("Invalid option")

    def shuffle_playlist(self):
        random.shuffle(self.songs)



TestArtist1 = Artist("Imagine Dragons", "01-08-2008", "United States")


album1 = Album("Night Vision", "Imagine Dragons", 2012)

album1.add_song("Radioactive", 2012)
album1.add_song("Demons", 2012)
album1.add_song("It's Time", 2012)
album1.add_song("30 Lives", 2013)
album1.add_song("A-OK", 2025)
album1.add_song("All For You", 2014)
album1.add_song("Amsterdam", 2010)

TestArtist1.add_album(album1)

for song in album1.songs:
    TestArtist1.add_song(song)

playlist1 = Playlist("Imagine Dragons Hits")
for song in album1.songs:
    playlist1.add_song(song)

TestArtist2 = Artist("Taylor Swift", "13-12-1989", "United States")

album2 = Album("Taylor Swift", "Taylor Swift", "2006")
album2.add_song("Tim McGraw", 2006)
album2.add_song("Picture To Burn", 2006)
album2.add_song("Teardrops On My Guitar", 2006)
album2.add_song("A Place In This World", 2006)
album2.add_song("Cold As You", 2006)
album2.add_song("The Outside", 2006)



TestArtist2.add_album(album2)

for song in album2.songs:
    TestArtist2.add_song(song)

playlist2 = Playlist("Taylor Swifts Hits")
for song in album2.songs:
    playlist2.add_song(song)





print("-----------------------------------------------------")
print("Print all songs from playlist(Imagine Dragons Hits)")
print("-----------------------------------------------------")
playlist1.print_all_songs()
print()

print("-----------------------------------------------------")
print("Shuffle of all songs from playlist(Taylor Swifts Hits")
print("-----------------------------------------------------")
playlist2.shuffle_playlist()
playlist1.print_all_songs()
print()

print("-----------------------------------------------------")
print("Songs in ASC Order from playlist(Imagine Dragons Hits)")
print("-----------------------------------------------------")
playlist1.sort_playlist("ASC")
playlist1.print_all_songs()
print()

print("-----------------------------------------------------")
print("Songs in DES Order from playlist(Taylor Swifts Hits)")
print("-----------------------------------------------------")
playlist1.sort_playlist("DES")
playlist2.print_all_songs()
print()




