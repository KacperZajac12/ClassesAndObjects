class Statistics:
    def __init__(self):
        self.set_numbers = []
        self.greatest = 0
        self.smallest = 0
        self.arithmetic_mean = 0
        self.median = 0

    def add_number(self, number):
        self.set_numbers.append(number)
        print(f"Dodano liczbe: {number}")

    def greatest_number(self):
        self.greatest = max(self.set_numbers)

    def smallest_number(self):
        self.smallest = min(self.set_numbers)

    def arithmetic_mean_number(self):
        self.arithmetic_mean = sum(self.set_numbers) / len(self.set_numbers)

    def median_number(self):
        middle_index = len(self.set_numbers) // 2
        self.sorted_list = sorted(self.set_numbers)

        if len(self.set_numbers) % 2 == 0:
            self.median = (
                self.sorted_list[middle_index] + self.sorted_list[middle_index + 1]
            ) / 2
        else:
            self.median = self.sorted_list[middle_index]

    def display_numbers(self):
        if len(self.set_numbers) == 0:
            print("Set is empty")
        else:
            " ".join(self.set_numbers)

    def display_info(self):
        print(f"Minimum: {self.smallest}")
        print(f"Maximum: {self.greatest}")
        print(f"Średnia arytmetyczna: {self.arithmetic_mean}")
        print(f"Mediana: {self.median}")


def main():
    liczby = Statistics()
    liczby.add_number(int(input("Napisz jakąś liczbe: ")))
    liczby.add_number(int(input("Napisz jakąś liczbe: ")))
    liczby.add_number(int(input("Napisz jakąś liczbe: ")))
    liczby.greatest_number()
    liczby.smallest_number()
    liczby.arithmetic_mean_number()
    liczby.median_number()
    liczby.display_info()


if __name__ == "__main__":
    main()
