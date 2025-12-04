# class definition
class Song:
    def __init__(self, performer, album, title, year):
        self.performer = performer
        self.album = album
        self.title = title
        self.year = year

    def __str__(self):
        return (
            f"{'Performer':<11} {self.performer:<30}\n"
            # :<30 oznacza ze ma 30 znaków na wypisanie danej wartosci z ulozeniem do lewej strony, jezeli wartosc bedzie mniejsza niz tutaj 30 to reszte wypelni pustymi znakami
            f"{'Album':<11} {self.album:<30}\n"
            f"{'Title':<11} {self.title:<30}\n"
            f"{'Year':<11} {self.year:<30}\n"
        )


# object creation
song1 = Song("Travis Scott", "ASTROWORLD", "Astrothunder", 2018)
song2 = Song("Playboi Carti", "MUSIC", "LIKE WHEEZY", 2025)

## object usage
print(song1)
print(song2)
