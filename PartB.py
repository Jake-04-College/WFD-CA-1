import unittest
from PartA import Song, Album, Artist, Playlist

class UnitTestforPartA(unittest.TestCase):

    def setUp(self):
        self.song1 = Song("Radioactive", "Imagine Dragons", "2012" )
        self.song2 = Song("Amsterdam", "Imagine Dragons", "2010")
        self.song3= Song("Believers", "Imagine Dragons", "2012")

        self.artist =  Artist("Imagine Dragons", "01-08-2008", "United States")
        self.album = Album("Night Vision", "Imagine Dragons", 2012)
        self.playlist = Playlist("Imagine Dragons Hits")

    def test_song_is_instance_of_Song(self):
        self.assertIsInstance(self.song1, Song)

    def test_album_is_instance_of_Album(self):
        self.assertIsInstance(self.album, Album)

    def test_artist_is_instance_of_Artist(self):
        self.assertIsInstance(self.artist, Artist)

    def test_playlist_is_instance_of_Playlist(self):
        self.assertIsInstance(self.playlist, Playlist)

    def test_song_is_NOT_instance_of_Song(self):
        self.assertNotIsInstance(self.song1, Album)

    def test_album_is_NOT_instance_of_Album(self):
        self.assertNotIsInstance(self.album, Song)

    def test_artist_is_NOT_instance_of_Artist(self):
        self.assertNotIsInstance(self.artist, Playlist)

    def test_playlist_is_NOT_instance_of_Playlist(self):
        self.assertNotIsInstance(self.playlist, Album)

    def test_identical_objects(self):
        song_copy = self.song1
        self.assertIs(self.song1, song_copy)

    def test_nonidentical_objects(self):
        self.assertIsNot(self.song1, self.song2)

    def test_album_add_song(self):
        self.album.add_song("Radioactive", 2012)
        self.assertEqual(len(self.album.songs), 1)

    def test_album_add_song_creates_song(self):
        self.album.add_song("Radioactive", 2012)
        self.assertIsInstance(self.album.songs[0], Song)

    def test_sorting_asc(self):
        self.playlist.add_song(self.song1)
        self.playlist.add_song(self.song2)
        self.playlist.add_song(self.song3)

        self.playlist.sort_playlist("ASC")
    
        self.assertEqual( ["Amsterdam", "Believers", "Radioactive"], [song.title for song in self.playlist.songs] )

    def test_sorting_desc(self):
        self.playlist.add_song(self.song1)
        self.playlist.add_song(self.song2)
        self.playlist.add_song(self.song3)

        self.playlist.sort_playlist("DES")
    
        self.assertEqual( ["Radioactive", "Believers", "Amsterdam"], [song.title for song in self.playlist.songs] )


        
if __name__ == "__main__":
    unittest.main()