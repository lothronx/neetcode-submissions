class Codec:
    def __init__(self):
        self.urls = {}
        self.dict = string.digits + string.ascii_letters

    def _randomShortString(self):
        return ''.join(choices(self.dict, k = 6))

    def encode(self, longUrl: str) -> str:
        """Encodes a URL to a shortened URL.
        """
        s = self._randomShortString()
        while s in self.urls:
            s = self._randomShortString()
        
        self.urls[s] = longUrl
        return "http://tinyurl.com/" + s

        

    def decode(self, shortUrl: str) -> str:
        """Decodes a shortened URL to its original URL.
        """
        s = shortUrl.split('/')[-1]

        return self.urls[s] or None
        

# Your Codec object will be instantiated and called as such:
# codec = Codec()
# codec.decode(codec.encode(url))