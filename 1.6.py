class Phone:
    def __init__(self, brand, model, price):
        self.model = model
        self.brand = brand
        self.price = price
        self.condition = 0
        self.is_on = False

    def battery_condition(self, condition):
        self.condition = condition

    def isOn(self):
        self.is_on = not self.is_on

    def display_information(self):
        print(f"I have {self.brand} {self.model}.")
        print(f"It have {self.condition} % battery condition.")
        print(f"It cost {self.price} zł.")
        if self.is_on:
            print("I'm currently using my phone.")
        else:
            print("I'm not using my phone.")


def main():
    moj_telefon = Phone("Iphone", "13", 2000)
    moj_telefon.battery_condition(76)
    moj_telefon.isOn()
    moj_telefon.isOn()
    moj_telefon.display_information()


if __name__ == "__main__":
    main()
