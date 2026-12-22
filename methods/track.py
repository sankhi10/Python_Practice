class Track:
    def __init__(self, title, artist, duration):
        self.title = title
        self.artist = artist
        self.duration = duration

    def __str__(self):
        return f"{self.title} by {self.artist}"

    def __repr__(self):
        return f"Track({self.title!r}, {self.artist!r}, {self.duration})"
        