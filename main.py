from sqlalchemy import select, func
from sqlalchemy.orm import Session

from database import engine, init_db

from connections import ConnectionAnalyzer
from content_analyzer import ContentAnalyzer

from models import User, Follower, Content, ActivitySession

CURRENT_USER_ID = 1

def sort_follower(session, user_id):
    followers = select(Follower).where(Follower.user_id == user_id)
    following = select(Follower).where(Follower.follower_id == user_id)

    followers = session.scalars(followers).all()
    following = session.scalars(following).all()

    return followers, following

def present_data(session: Session, user_id: int = CURRENT_USER_ID):
    input("Hello, welcome to Instagram Wrapped!")
    input("Are you ready to see an analysis of your followers?")
    followers, following = sort_follower(session, user_id)
    connections_analysis = ConnectionAnalyzer(followers, following)
    print(connections_analysis.get_connection_stats())

    # Present content analysis
    input("Wow! Are you ready to see a content analysis next?")
    input("First, let's see how many reels and posts you liked!")

    content_rows = session.scalars(select(Content)).all()
    content_analysis = ContentAnalyzer(content_rows)
    print(content_analysis.get_total_content())

    input("Next, lets see your top 5 creators!")
    top_creators = content_analysis.get_top_creators()
    for creator_id, count in top_creators:
        creator = session.get(User, creator_id)
        print(f"{creator.user_name}: {count} posts liked")

    input("Awesome! Next, let's see what your top categories were.")
    top_categories = content_analysis.get_content_categories()
    for category, count in top_categories.items():
        print(f"{category}: {count} posts liked")
    top_category, count = max(top_categories.items())
    print(f"Wow, your top category was {content_analysis.get_top_category()}!")

    input("Let's move on. I want to see your top 5 posts!")
    top_posts = content_analysis.get_top_content()
    for post in top_posts:
        print(f"{post.caption} ({post.content}) - Likes: {post.likes}, Comments:{post.comments}, Shares: {post.shares}")

    print("That's all! Come back next year!")


def main():
    init_db()

    with Session(engine) as session:
        # print(engine.url)
        # print("users:", session.scalar(select(func.count()).select_from(User)))
        # print("follower rows:", session.scalar(select(func.count()).select_from(Follower)))
        # for row in session.scalars(select(Follower).limit(5)):
        #     print(row.user_id, row.follower_id)
        present_data(session, CURRENT_USER_ID)

if __name__ == "__main__":
    main()