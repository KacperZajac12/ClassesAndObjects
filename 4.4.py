from e_book import book


def main():
    harry_potter = book("Kamień Filozoficzny", "J.K Rowling", 400)
    harry_potter.set_page(1)
    harry_potter.display_info()
    harry_potter.increase_page()
    harry_potter.increase_page()
    harry_potter.increase_page()
    harry_potter.display_info()
    harry_potter.close_book()
    harry_potter.increase_page()
    harry_potter.increase_page()


if __name__ == "__main__":
    main()
