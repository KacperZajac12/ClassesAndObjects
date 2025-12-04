class book:
    def __init__(self, title, author, number_pages):
        self.title = title
        self.author = author
        self.number_pages = number_pages
        self.opened = False
        self.current_page = 0

    def set_page(self, page):
        self.opened = True
        self.current_page = page

    def close_book(self):
        self.opened = False
        self.current_page = 0

    def increase_page(self):
        if self.opened:
            self.current_page += 1
        else:
            print("Book is closed")

    def decrease_page(self):
        if self.opened:
            self.current_page -= 1
        else:
            print("Book is closed")

    def display_info(self):
        print(f"Title: {self.title}")
        print(f"Author: {self.author}")
        print(f"Number of pages: {self.number_pages}")
        if self.opened:
            print(f"We are currently on page {self.current_page}")
