"""
Code to fill the database with sample data.
Run once on an empty database: python fill_data.py
"""

from models import ActivitySession, Content, Follower, Message, User

from datetime import datetime

# Initialize our database

# user_id 1 is the account owner, 2-5 are the people they message, 6-8 are other
# followers, and 9-13 are accounts whose posts show up in Content.
# A few users have no display_name, like in the real data.
USERS = [
    User(user_id=1, user_name="alex.sample", display_name="Alex Sample"),
    User(user_id=2, user_name="maya.rivers", display_name="Maya Rivers"),
    User(user_id=3, user_name="jordan_k22", display_name="Jordan K"),
    User(user_id=4, user_name="sam.ortiz", display_name="Sam Ortiz"),
    User(user_id=5, user_name="teo.larsen", display_name="teo"),
    User(user_id=6, user_name="priya.shah", display_name="Priya Shah"),
    User(user_id=7, user_name="luca_moreno", display_name="Luca Moreno"),
    User(user_id=8, user_name="nora.baker22", display_name=None),
    User(user_id=9, user_name="goalcentral", display_name="Goal Central | Soccer news & highlights"),
    User(user_id=10, user_name="beatlabstudio", display_name="Beat Lab Studio"),
    User(user_id=11, user_name="clutchclips", display_name="Clutch Clips | Gaming & esports"),
    User(user_id=12, user_name="relatablehub", display_name=None),
    User(user_id=13, user_name="memecentral", display_name="Meme Central"),
]

# follower_id follows user_id (everyone here follows the account owner, user 1)
FOLLOWERS = [
    # Accounts that follow user
    Follower(follower_id=2, user_id=1),
    Follower(follower_id=3, user_id=1),
    Follower(follower_id=4, user_id=1),
    Follower(follower_id=5, user_id=1),
    Follower(follower_id=6, user_id=1),
    Follower(follower_id=7, user_id=1),
    Follower(follower_id=8, user_id=1),

    # accounts user 1 follows
    Follower(follower_id=1, user_id=2),
    Follower(follower_id=1, user_id=3),
    Follower(follower_id=1, user_id=4),
    Follower(follower_id=1, user_id=5),
    Follower(follower_id=1, user_id=6),
    Follower(follower_id=1, user_id=7),
    Follower(follower_id=1, user_id=9),   # goalcentral
    Follower(follower_id=1, user_id=10),  # beatlabstudio
    Follower(follower_id=1, user_id=11)
]

# user_id is the creator of the post; post_time is UTC and can be missing,
# and so can the caption. content is the post / reel link.
CONTENT = [
    Content(content_id=1, user_id=9, post_time=datetime(2026, 3, 14, 19, 42, 10),
            content="https://www.instagram.com/p/DsTpkr0cStY/", caption="What a goal! ⚽🔥",
            category="Sports", likes=8421, comments=214, shares=96),
    Content(content_id=2, user_id=9, post_time=datetime(2026, 4, 2, 21, 5, 33),
            content="https://www.instagram.com/reel/DI0b3jRtaWr/", caption="Derby day is here ⚽ #fyp",
            category="Sports", likes=15230, comments=480, shares=311),
    Content(content_id=3, user_id=9, post_time=datetime(2026, 5, 21, 17, 30, 0),
            content="https://www.instagram.com/reel/D1F8ResqEDu/", caption="That save though 🧤",
            category="Sports", likes=6120, comments=150, shares=88),
    Content(content_id=4, user_id=9, post_time=datetime(2026, 9, 12, 20, 15, 47),
            content="https://www.instagram.com/p/D4qWB8dWKnH/", caption="Matchday vibes",
            category="Sports", likes=3904, comments=77, shares=42),
    Content(content_id=5, user_id=9, post_time=datetime(2026, 11, 7, 22, 48, 2),
            content="https://www.instagram.com/reel/DfDNxSIvPZZ/", caption="Full time, and what a game #reels",
            category="Sports", likes=11877, comments=302, shares=190),
    Content(content_id=6, user_id=10, post_time=datetime(2026, 4, 18, 3, 11, 29),
            content="https://www.instagram.com/reel/DHgaKwVJ7fa/", caption="Late night mixing 🎧",
            category="Music", likes=2210, comments=64, shares=31),
    Content(content_id=7, user_id=10, post_time=datetime(2026, 6, 5, 15, 22, 18),
            content="https://www.instagram.com/p/DUVsWmflzdE/", caption="New beat just dropped 🎶 #explore",
            category="Music", likes=4785, comments=120, shares=85),
    Content(content_id=8, user_id=10, post_time=datetime(2026, 8, 29, 1, 47, 55),
            content="https://www.instagram.com/reel/DC9qEwjky40/", caption="Which sample should I flip next?",
            category="Music", likes=1932, comments=211, shares=17),
    Content(content_id=9, user_id=10, post_time=datetime(2026, 10, 16, 14, 9, 40),
            content="https://www.instagram.com/p/D63fFKcZjR4/", caption=None,
            category="Music", likes=1340, comments=25, shares=9),
    Content(content_id=10, user_id=11, post_time=datetime(2026, 5, 9, 23, 58, 12),
            content="https://www.instagram.com/reel/DXlD6gNCFba/", caption="Clutch of the year 🎮 #fyp #viral",
            category="Gaming", likes=24510, comments=733, shares=540),
    Content(content_id=11, user_id=11, post_time=datetime(2026, 7, 23, 18, 33, 21),
            content="https://www.instagram.com/reel/DkTj0rLGlko/", caption="1v4 and somehow won",
            category="Gaming", likes=18344, comments=590, shares=402),
    Content(content_id=12, user_id=11, post_time=datetime(2026, 10, 3, 20, 41, 9),
            content="https://www.instagram.com/reel/DU8JZpDE0iG/", caption="That ending though 😭",
            category="Gaming", likes=9200, comments=340, shares=128),
    Content(content_id=13, user_id=12, post_time=datetime(2026, 3, 30, 12, 5, 0),
            content="https://www.instagram.com/p/D4Y9OJFLJOq/", caption="Monday energy 💀",
            category="Memes", likes=5600, comments=98, shares=120),
    Content(content_id=14, user_id=12, post_time=datetime(2026, 9, 28, 8, 17, 44),
            content="https://www.instagram.com/reel/DThf4VucSmE/", caption="Nobody: ... Me at 3am:",
            category="Memes", likes=31990, comments=1204, shares=2655),
    Content(content_id=15, user_id=13, post_time=datetime(2026, 6, 14, 16, 25, 31),
            content="https://www.instagram.com/reel/DEPFjbD0kH8/",
            caption="Me pretending I understood the assignment 😂 #trending",
            category="Memes", likes=45200, comments=1980, shares=4120),
    Content(content_id=16, user_id=13, post_time=datetime(2026, 11, 19, 9, 0, 12),
            content="https://www.instagram.com/p/DfribxUdl7d/", caption="The group chat right now",
            category="Memes", likes=12750, comments=455, shares=880),
    Content(content_id=17, user_id=6, post_time=datetime(2026, 8, 10, 10, 12, 36),
            content="https://www.instagram.com/p/DMXGjtEkDnN/", caption="Golden hour 🌅",
            category="Lifestyle", likes=410, comments=23, shares=2),
    Content(content_id=18, user_id=7, post_time=datetime(2026, 7, 4, 13, 50, 8),
            content="https://www.instagram.com/p/DXTPyLsxPFk/", caption="Coffee first ☕",
            category="Lifestyle", likes=275, comments=11, shares=1),
    Content(content_id=19, user_id=2, post_time=datetime(2026, 10, 25, 11, 30, 45),
            content="https://www.instagram.com/p/DOCj2ISaJiH/", caption="Weekend mode: on ✨",
            category="Lifestyle", likes=512, comments=38, shares=4),
    Content(content_id=20, user_id=9, post_time=None,
            content="https://www.instagram.com/reel/DOool8DklZD/",
            caption="Unreal finish from outside the box 😮",
            category="Sports", likes=7305, comments=181, shares=77),
]

# Listed oldest to newest: a higher message_id means a later message.
# Conversations: Maya (1-8), Jordan (9-16), Sam (17-23), Teo (24-28), Maya again (29-36).
MESSAGES = [
    Message(message_id=1, sender_id=1, recipient_id=2, text="hey, are you coming to the game saturday?"),
    Message(message_id=2, sender_id=2, recipient_id=1, text="yes!! what time does it start"),
    Message(message_id=3, sender_id=1, recipient_id=2, text="kickoff is at 7, i'll pick you up at 6"),
    Message(message_id=4, sender_id=2, recipient_id=1, text="perfect, i'll bring snacks"),
    Message(message_id=5, sender_id=2, recipient_id=1, text="do you want the salty ones or the sweet ones?"),
    Message(message_id=6, sender_id=1, recipient_id=2, text="salty obviously 😂"),
    Message(message_id=7, sender_id=2, recipient_id=1, text="knew it lol"),
    Message(message_id=8, sender_id=1, recipient_id=2, text="see you saturday"),

    Message(message_id=9, sender_id=3, recipient_id=1, text="did you finish the beat you were working on?"),
    Message(message_id=10, sender_id=1, recipient_id=3, text="almost, the drums still sound off"),
    Message(message_id=11, sender_id=3, recipient_id=1, text="send it over i'll take a listen"),
    Message(message_id=12, sender_id=1, recipient_id=3, text="ok sending the link now"),
    Message(message_id=13, sender_id=1, recipient_id=3, text="let me know what you think"),
    Message(message_id=14, sender_id=3, recipient_id=1, text="this is actually really good 🔥"),
    Message(message_id=15, sender_id=3, recipient_id=1, text="the bass line is so clean"),
    Message(message_id=16, sender_id=1, recipient_id=3, text="thanks!! that means a lot"),

    Message(message_id=17, sender_id=4, recipient_id=1, text="are you playing tonight?"),
    Message(message_id=18, sender_id=1, recipient_id=4, text="yeah, hop on in 10"),
    Message(message_id=19, sender_id=4, recipient_id=1, text="bet"),
    Message(message_id=20, sender_id=4, recipient_id=1, text="squad is already in the lobby"),
    Message(message_id=21, sender_id=1, recipient_id=4, text="coming now, one sec"),
    Message(message_id=22, sender_id=1, recipient_id=4, text="ok that last round was insane 😭"),
    Message(message_id=23, sender_id=4, recipient_id=1, text="clutch of the year fr"),

    Message(message_id=24, sender_id=5, recipient_id=1, text="yo happy birthday!!"),
    Message(message_id=25, sender_id=1, recipient_id=5, text="thank you!! 🎉"),
    Message(message_id=26, sender_id=5, recipient_id=1, text="we should get food this weekend"),
    Message(message_id=27, sender_id=1, recipient_id=5, text="yes, i'm free saturday after the game"),
    Message(message_id=28, sender_id=5, recipient_id=1, text="sounds good, i'll find a place"),

    Message(message_id=29, sender_id=1, recipient_id=2, text="that game was so good"),
    Message(message_id=30, sender_id=2, recipient_id=1, text="best match all season, can't believe that last-minute goal"),
    Message(message_id=31, sender_id=1, recipient_id=2, text="my voice is gone from yelling lol"),
    Message(message_id=32, sender_id=2, recipient_id=1, text="same 😂"),
    Message(message_id=33, sender_id=2, recipient_id=1, text="send me the photos from the stadium"),
    Message(message_id=34, sender_id=1, recipient_id=2, text="ok uploading them tonight"),
    Message(message_id=35, sender_id=2, recipient_id=1, text="you're the best"),
    Message(message_id=36, sender_id=1, recipient_id=2, text="anytime ❤️"),
]

# start_time is UTC; duration is in seconds and is None when no logout was recorded
ACTIVITY_SESSIONS = [
    ActivitySession(session_id=1, user_id=1, start_time=datetime(2026, 7, 19, 17, 56, 53), duration=None),
    ActivitySession(session_id=2, user_id=1, start_time=datetime(2026, 8, 2, 22, 50, 51), duration=1503),
    ActivitySession(session_id=3, user_id=1, start_time=datetime(2026, 10, 27, 1, 30, 16), duration=None),
    ActivitySession(session_id=4, user_id=1, start_time=datetime(2026, 11, 1, 15, 42, 56), duration=1538),
]


def seed_db(session):
    """Add the starting rows. Users first, then followers and content, then messages
    and activity sessions, so every foreign key points at a row that already exists."""
    session.add_all(USERS)
    session.flush()
    session.add_all(FOLLOWERS)
    session.add_all(CONTENT)
    session.flush()
    session.add_all(MESSAGES)
    session.add_all(ACTIVITY_SESSIONS)
    session.commit()