import json

with open("annotations_20.json", encoding="utf-8") as f:
    episodes = json.load(f)

print("Episodes:", len(episodes))

total = 0
for episode in episodes:
    total = total + len(episode["subtask"])

print("Segments:", total)
durations = {
    "reach": [],
    "grasp": [],
    "move": [],
    "place_release": [],
    "return": [],
}

for episode in episodes:
    for segment in episode["subtask"]:
        label = segment["timelinelabels"][0]
        start = segment["ranges"][0]["start"]
        end = segment["ranges"][0]["end"]
        seconds = (end - start + 1) / 30
        durations[label].append(seconds)

for label in durations:
    values = durations[label]
    mean = sum(values) / len(values)
    print(label, len(values), round(mean, 2),round(min(values),2),round(max(values),2))