
from content_analyzer import ContentAnalyzer

content = [
    {
        "user_name": "beatlabstudio",
        "content": "https://instagram.com/reel/123",
        "category": "Music",
        "likes": 100,
        "comments": 20,
        "shares": 10
    },
    {
        "user_name": "goalcentral",
        "content": "https://instagram.com/p/456",
        "category": "Sports",
        "likes": 200,
        "comments": 30,
        "shares": 15
    },
    {
        "user_name": "beatlabstudio",
        "content": "https://instagram.com/reel/789",
        "category": "Music",
        "likes": 150,
        "comments": 40,
        "shares": 20
    }
]

analyzer = ContentAnalyzer(content)

print(analyzer.get_total_content())
print(analyzer.get_top_creators())
print(analyzer.get_content_categories())
print(analyzer.get_top_content())
