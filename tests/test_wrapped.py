from sqlalchemy import create_engine, select
from sqlalchemy.orm import Session

from database import Base
from models import User, Follower, Content
from content_analyzer import ContentAnalyzer
from connections import ConnectionAnalyzer
from main import sort_follower


def sample_content():
    return [
        Content(
            content_id=1,
            user_id=9,
            content="https://www.instagram.com/p/1/",
            caption="Goal!",
            category="Sports",
            likes=100,
            comments=10,
            shares=5,
        ),
        Content(
            content_id=2,
            user_id=9,
            content="https://www.instagram.com/reel/2/",
            caption="Derby day",
            category="Sports",
            likes=500,
            comments=50,
            shares=25,
        ),
        Content(
            content_id=3,
            user_id=10,
            content="https://www.instagram.com/reel/3/",
            caption="New beat",
            category="Music",
            likes=200,
            comments=20,
            shares=10,
        ),
        Content(
            content_id=4,
            user_id=11,
            content="https://www.instagram.com/reel/4/",
            caption="Clutch play",
            category="Gaming",
            likes=400,
            comments=40,
            shares=20,
        ),
        Content(
            content_id=5,
            user_id=12,
            content="https://www.instagram.com/p/5/",
            caption=None,
            category="Memes",
            likes=300,
            comments=30,
            shares=15,
        ),
        Content(
            content_id=6,
            user_id=13,
            content="https://www.instagram.com/p/6/",
            caption="Weekend vibes",
            category="Lifestyle",
            likes=50,
            comments=5,
            shares=1,
        ),
    ]


def test_total_content():
    analyzer = ContentAnalyzer(sample_content())
    result = analyzer.get_total_content()

    assert result == {
        "total_content": 6,
        "posts": 3,
        "reels": 3,
    }


def test_top_creators():
    analyzer = ContentAnalyzer(sample_content())
    result = analyzer.get_top_creators()

    assert len(result) == 5
    assert result[0] == (9, 2)


def test_content_categories():
    analyzer = ContentAnalyzer(sample_content())
    result = analyzer.get_content_categories()

    assert result == {
        "Sports": 2,
        "Music": 1,
        "Gaming": 1,
        "Memes": 1,
        "Lifestyle": 1,
    }


def test_top_category():
    analyzer = ContentAnalyzer(sample_content())
    result = analyzer.get_top_category()

    assert isinstance(result, str)
    assert result == "Sports"


def test_top_content():
    analyzer = ContentAnalyzer(sample_content())
    top = analyzer.get_top_content()

    # Caps at 5 items, ordered from highest to lowest total engagement
    assert len(top) == 5
    assert [post.content_id for post in top] == [2, 4, 5, 3, 1]


def test_database_queries():
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(engine)

    with Session(engine) as session:
        session.add_all([
            User(user_id=1, user_name="alex.sample", display_name="Alex"),
            User(user_id=2, user_name="maya.rivers", display_name="Maya"),
            User(user_id=9, user_name="goalcentral", display_name="Goal Central"),
        ])
        session.flush()

        session.add_all([
            Follower(follower_id=2, user_id=1),
            Follower(follower_id=1, user_id=2),
            Follower(follower_id=1, user_id=9),
        ])
        session.add_all(sample_content())
        session.commit()

        followers, following = sort_follower(session, user_id=1)
        assert len(followers) == 1
        assert len(following) == 2

        rows = session.scalars(select(Content)).all()
        analyzer = ContentAnalyzer(rows)
        creator_id, count = analyzer.get_top_creators()[0]
        creator = session.get(User, creator_id)

        assert creator.user_name == "goalcentral"
        assert count == 2