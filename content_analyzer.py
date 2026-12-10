
# Counter counts how many times an item appears
from collections import Counter

class ContentAnalyzer:
    def __init__(self, content):
        self.content = content

    # Counts the total number of posts and reels
    def get_total_content(self):
        posts = 0
        reels = 0

        for item in self.content:
            if "/reel/" in item.content:
                reels += 1
            else:
                posts += 1

        return {
            "total_content": len(self.content),
            "posts": posts,
            "reels": reels
        }

    # Finds the 5 most common creators
    def get_top_creators(self):
        creators = [item.user_id for item in self.content]
        return Counter(creators).most_common(5)

    # Counts how much content is in each category
    def get_content_categories(self):
        categories = [item.category for item in self.content]
        return dict(Counter(categories))

    # Finds the 5 posts with the most engagement
    def get_top_content(self):
        return sorted(
            self.content,
            key=lambda item: item.likes + item.comments + item.shares,
            reverse=True
        )[:5]

    # Get top category
    def get_top_category(self):
        categories = [item.category for item in self.content]
        if not categories:
            return None
        return Counter(categories).most_common(1)[0][0]