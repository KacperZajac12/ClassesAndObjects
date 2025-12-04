class TaxiRide:
    def __init__(self, rate_per_km):
        self.rate_per_km = rate_per_km  # value in € (e.g. €2)
        self.distance = 0
        self.fare = 0

    def calculate_fare(self, distance):
        self.distance = distance
        self.fare = self.distance * self.rate_per_km

    def printReceipt(self):
        print(f"Rate: {self.rate_per_km}")
        print(f"Distance: {self.distance}")
        print(f"Fare: {self.fare}")


def main():
    # your program
    print("FIRST RIDE")
    ride1 = TaxiRide(20)
    ride1.distance = 30
    ride1.calculate_fare(30)
    ride1.printReceipt()
    print()

    print("SECOND RIDE")
    ride2 = TaxiRide(10)
    ride2.distance = 5
    ride2.calculate_fare(5)
    ride2.printReceipt()


if __name__ == "__main__":
    main()
