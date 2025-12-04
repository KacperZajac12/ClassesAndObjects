from tv import TV


def main():
    samsung = TV()
    samsung.show_status()
    samsung.turn_on()
    samsung.show_status()
    samsung.set_channel(5)
    samsung.show_status()
    samsung.turn_off()
    samsung.show_status()


if __name__ == "__main__":
    main()
