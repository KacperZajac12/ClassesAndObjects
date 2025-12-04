from tv import TV


def main():
    samsung = TV()
    samsung.turn_on()
    samsung.show_channels()
    samsung.set_channels("TVP1")
    samsung.set_channels("TVP2")
    samsung.set_channel(2)
    samsung.show_status()
    samsung.set_channels("TVP3")
    samsung.set_channels("Disney XD")
    samsung.set_channel(4)
    samsung.show_channels()
    samsung.set_channels("Nickeledeon")
    samsung.set_channels("Polsat")
    samsung.set_channels("TVN")
    samsung.set_channel(5)
    samsung.show_status()
    samsung.set_channels("Filmbox")
    samsung.volume_increase()
    samsung.volume_increase()
    samsung.volume_increase()
    samsung.show_status()
    samsung.set_channels("Discovery")
    samsung.show_channels()
    samsung.volume_decrease()
    samsung.show_status()
    samsung.turn_off()


if __name__ == "__main__":
    main()
