
from connections import ConnectionAnalyzer

followers = ["alexis", "sam", "jacob", "alexis_spam"]
following = ["alexis", "sam", "jacob"]

analyzer = ConnectionAnalyzer(followers, following)

stats = analyzer.get_connection_stats()

for key, value in stats.items():
    print(f"{key}: {value}")
