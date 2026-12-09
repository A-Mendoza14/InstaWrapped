from connections import ConnectionAnalyzer
from database import session
from models import User, Follower

# Get followers from database
followers = [
    user.user_name
    for user in session.query(User).join(
        Follower, User.id == Follower.follower_id
    ).filter(Follower.user_id == 1).all()
]

# Get following from database
following = [
    user.user_name
    for user in session.query(User).join(
        Follower, User.id == Follower.user_id
    ).filter(Follower.follower_id == 1).all()
]

# Analyze connections
print(ConnectionAnalyzer(followers, following).get_connection_stats())