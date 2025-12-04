from tv import TV


def main():
    samsung = TV()
    samsung.show_status()
    samsung.turn_on()
    samsung.show_channels()
    samsung.set_channels("TVP1")
    samsung.set_channels("TVP2")
    samsung.set_channels("Polsat")
    samsung.set_channels("TVN")
    samsung.set_channels("Filmbox")
    samsung.set_channels("Discovery")
    samsung.show_channels()
    samsung.show_status()
    samsung.turn_off()


if __name__ == "__main__":
    main()
