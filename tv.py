# tv.py file
# class definition
class TV:
    def __init__(self):
        self.is_on = False
        self.channel = 1
        self.channels_list = []
        self.volume = 0

    def turn_off(self):
        self.is_on = False

    def turn_on(self):
        self.is_on = True

    def channel_no(self):
        if self.is_on:
            print(f"TV is turned on, channel {self.channel}")

    def set_channel(self, number):
        self.channel = number

    def set_channels(self, content):
        self.channels_list.append(content)
        print(f"Added new channel: {content}")

    def show_channels(self):
        count = 1
        if len(self.channels_list) == 0:
            print("You need to program TV first to display the channels")
        else:
            for i in self.channels_list:
                print(f"{count}. {i}")
                count += 1

    def volume_increase(self):
        if self.volume == 10:
            return None
        else:
            self.volume += 1

    def volume_decrease(self):
        if self.volume == 0:
            return None
        else:
            self.volume -= 1

    def show_status(self):
        channel_name = self.channels_list[self.channel - 1]
        if self.is_on:
            print(
                f"TV is turned on, channel {self.channel} ({channel_name}), volume: {self.volume}"
            )
        elif self.is_on and channel_name > len(self.channels_list):
            print(f"TV is turned on, channel {self.channel}, volume: {self.volume}")
        else:
            print("TV is turned off")
