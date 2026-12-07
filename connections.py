class ConnectionAnalyzer:
    def __init__(self, followers, following):
        self.followers = followers
        self.following = following

    def get_connection_stats(self):
        mutuals = [user for user in self.followers if user in self.following]
        not_following_back = [user for user in self.following if user not in self.followers]
        fans = [user for user in self.followers if user not in self.following]

        return {
            "total_followers": len(self.followers),
            "total_following": len(self.following),
            "mutuals": mutuals,
            "not_following_back": not_following_back,
            "fans": fans
        }