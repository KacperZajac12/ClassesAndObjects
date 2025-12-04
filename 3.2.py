from tv import TV


def main():
    samsung = TV()
    samsung.turn_on()
    samsung.turn_off()
    samsung.show_status()
    samsung.turn_on()
    samsung.channel_no()


if __name__ == "__main__":
    main()
