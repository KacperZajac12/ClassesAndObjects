class C:
    def __init__(self, sectors):
        """
        sectors: dict, np. {"A":120, "D":150, "G":90, "K":110}
        """
        self.sectors = sectors

    def m1(self, s, n):
        """
        Zmienia liczbę kibiców w sektorze s lub dodaje nowy sektor s z n kibicami
        """
        self.sectors[s] = n

    def m2(self, s):
        """
        Zwraca sumę kibiców w sektorach podanych w stringu s
        """
        total = 0
        for sector in s:
            total += self.sectors.get(sector, 0)
        return total
