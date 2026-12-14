import sqlite3

def get_games_by_publisher(keyword):

    with sqlite3.connect("db/TopGamesDB.db") as connection:
        cursor = connection.cursor()

        keyword_lower = keyword.lower()

        cursor.execute("""
            SELECT Game.name, Publisher.name
            FROM Game
            JOIN GamePublisher ON Game.id = GamePublisher.gameId
            JOIN Publisher ON Publisher.id = GamePublisher.publisherId
            WHERE LOWER(Publisher.name) LIKE ?
            ORDER BY Game.name;
        """, (f"%{keyword_lower}%",))

        return cursor.fetchall()

games = get_games_by_publisher("sony")

for game in games:
    print(game)