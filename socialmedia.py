class SocialMediaProfile:
    def __init__(self, username):
        self.username = username
        self.posts = []

    def add_post(self, content):
        self.posts.append(content)
        print(f"{self.username} added a new post: {content}")

    def displayTimeline(self):
        count = 1
        for i in self.posts:
            print(f"{count}.{i}")
            count += 1


user1 = SocialMediaProfile("johndoe")
user1.add_post("Hello, World")
user1.add_post("Had a great day at the park!")
user1.add_post("What's up, Natalie? How are you")

user1.displayTimeline()
