class Employee:
    def __init__(self, name, surname, age, seniority):
        self.name = name
        self.surname = surname
        self.age = age
        self.seniority = seniority

    def __str__(self):
        # Sprawdzamy, czy osoba jest dorosła
        if self.age >= 18:
            # Dorosły: wielkie litery, pierwsza litera imienia + nazwisko
            return f"{self.surname.upper()}{self.name[0].upper()}{self.seniority}"
        else:
            # Niepełnoletni: małe litery, imię + nazwisko w lowercase
            return f"{self.name.lower()[0]}{self.surname.lower()}{self.seniority}"


def main():
    e1 = Employee("Anna", "May", 17, 7)
    e2 = Employee("George", "Brown", 21, 4)
    print(str(e1))
    print(str(e2))


if __name__ == "__main__":
    main()
