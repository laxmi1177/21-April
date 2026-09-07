# 1. Create a Python class called Song representing a Spotify song with attributes title, artist, and duration. Instantiate two Song objects and print their details.
print("--------------------------------------------------------------------")
class Song:
    def __init__(self, title, artist, duration):
        self.title = title
        self.artist = artist
        self.duration = duration

    def display_details(self):
        print("Title:", self.title)
        print("Artist:", self.artist)
        print("Duration:", self.duration, "minutes")


song1 = Song("Perfect", "Ed Sheeran", 4.2)
song2 = Song("Believer", "Imagine Dragons", 3.7)

song1.display_details()
song2.display_details()
# 2. Build a subclass called Podcast that inherits from the Song class, adds a new attribute host, and overrides the __str__ method to display all details including the host.
print("--------------------------------------------------------------------")
class Song:
    def __init__(self, title, artist, duration):
        self.title = title
        self.artist = artist
        self.duration = duration


class Podcast(Song):
    def __init__(self, title, artist, duration, host):
        super().__init__(title, artist, duration)
        self.host = host

    def __str__(self):
        return "Title: " + self.title + ", Artist: " + self.artist + ", Duration: " + str(self.duration) + " minutes, Host: " + self.host


podcast = Podcast("Tech Talk", "Spotify", 45, "Rahul")

print(podcast)

# 3. Write a Playlist class that can store a list of Song and Podcast objects. Add a method add_item() to add songs or podcasts to the playlist, and a method show_playlist() to print all items with their details.
print("--------------------------------------------------------------------")
class Song:
    def __init__(self, title, artist, duration):
        self.title = title
        self.artist = artist
        self.duration = duration

    def __str__(self):
        return "Song: " + self.title + ", Artist: " + self.artist + ", Duration: " + str(self.duration) + " minutes"


class Podcast(Song):
    def __init__(self, title, artist, duration, host):
        super().__init__(title, artist, duration)
        self.host = host

    def __str__(self):
        return "Podcast: " + self.title + ", Host: " + self.host + ", Duration: " + str(self.duration) + " minutes"


class Playlist:
    def __init__(self):
        self.items = []

    def add_item(self, item):
        self.items.append(item)

    def show_playlist(self):
        for item in self.items:
            print(item)


song = Song("Perfect", "Ed Sheeran", 4.2)
podcast = Podcast("Tech Talk", "Spotify", 45, "Rahul")

playlist = Playlist()

playlist.add_item(song)
playlist.add_item(podcast)

playlist.show_playlist()
# 4. Given the following code for a class UserProfile, extend it to create an InfluencerProfile subclass that adds a followers attribute and a method get_influencer_level() which returns 'Micro', 'Macro', or 'Mega' based on the number of followers.<br><br><em><strong>Hint:</strong> Micro: < 10,000, Macro: 10,000–1,000,000, Mega: > 1,000,000</em>
print("--------------------------------------------------------------------")
class UserProfile:
    def __init__(self, username):
        self.username = username


class InfluencerProfile(UserProfile):
    def __init__(self, username, followers):
        super().__init__(username)
        self.followers = followers

    def get_influencer_level(self):
        if self.followers < 10000:
            return "Micro"
        elif self.followers <= 1000000:
            return "Macro"
        else:
            return "Mega"


user = InfluencerProfile("Laxmi", 50000)

print("Username:", user.username)
print("Followers:", user.followers)
print("Level:", user.get_influencer_level())
# 5. Use ChatGPT to generate Python code for a base Notification class and two subclasses: EmailNotification and SMSNotification. Each subclass should have a send() method that prints a message indicating the type of notification sent. Paste the code you received and run it to demonstrate inheritance.
print("--------------------------------------------------------------------")
class Notification:
    def send(self):
        print("Notification sent")


class EmailNotification(Notification):
    def send(self):
        print("Email notification sent")


class SMSNotification(Notification):
    def send(self):
        print("SMS notification sent")


email = EmailNotification()
sms = SMSNotification()

email.send()
sms.send()