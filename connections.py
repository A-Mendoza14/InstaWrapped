class ConnectionAnalyzer:
    def __init__(self, followers, following):
        self.follower_ids = {row.follower_id for row in followers}
        self.following_ids = {row.user_id for row in following}

    def get_connection_stats(self):
        mutuals = [user for user in self.follower_ids if user in self.following_ids]
        not_following_back = [user for user in self.following_ids if user not in self.follower_ids]
        fans = [user for user in self.follower_ids if user not in self.following_ids]

        return {
            "total_followers": len(self.follower_ids),
            "total_following": len(self.following_ids),
            "mutuals": mutuals,
            "not_following_back": not_following_back,
            "fans": fans
        }