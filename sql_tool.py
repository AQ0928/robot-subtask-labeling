import json
import sqlite3

with open("annotations_20.json", encoding="utf-8") as f:
    episodes = json.load(f)

db = sqlite3.connect("robot.db")
db.execute("DROP TABLE IF EXISTS segments")
db.execute("CREATE TABLE segments (episode TEXT, label TEXT, start_frame INTEGER, end_frame INTEGER, seconds REAL)")

for episode in episodes:
    name = "episode_" + episode["video"].split("episode_")[1].replace(".mp4", "")
    for segment in episode["subtask"]:
        label = segment["timelinelabels"][0]
        start = segment["ranges"][0]["start"]
        end = segment["ranges"][0]["end"]
        seconds = (end - start + 1) / 30
        db.execute("INSERT INTO segments VALUES (?, ?, ?, ?, ?)", (name, label, start, end, seconds))
db.commit()

with open("queries.sql", encoding="utf-8-sig") as f:
    text = f.read()

for query in text.split(";"):
    query = query.strip()
    if not query:
        continue
    print("\n" + query)
    result = db.execute(query)
    print(" | ".join(column[0] for column in result.description))
    for row in result:
        print(" | ".join(str(value) for value in row))
