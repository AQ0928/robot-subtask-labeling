# Check robot subtask labels. The original annotation file is not changed.
import csv
import json
from pathlib import Path

# Find files in the same folder as this script.
folder = Path(__file__).resolve().parent
with open(folder / "annotations_20.json", encoding="utf-8") as f:
    episodes = json.load(f)

# Every episode must have these five labels in this order.
expected = ["reach", "grasp", "move", "place_release", "return"]
results = []  # Each item is one row for the CSV file.

def add(name, label, check, detail):
    results.append([name, label, check, detail])

print("QA check report")
print("ERROR = must fix | gap = allowed | review = look at the video")
total = 0
for episode in episodes:
    # Get the episode name from the video path.
    name = "episode_" + episode["video"].split("episode_")[1].replace(".mp4", "")
    segments = episode["subtask"]
    total = total + len(segments)
    labels = []
    for segment in segments:
        labels.append(segment["timelinelabels"][0])
    # Check 1: the labels must match the expected list exactly.
    if labels != expected:
        add(name, "", "ERROR: label order", "Found: " + ", ".join(labels))

    for i in range(len(segments)):
        label = labels[i]
        start = segments[i]["ranges"][0]["start"]
        end = segments[i]["ranges"][0]["end"]
        # Check 2: the start frame must not come after the end frame.
        if start > end:
            add(name, label, "ERROR: start after end", f"Start {start} is after end {end}")
        else:
            # Check 3: both start and end frames count. Videos are 30 fps.
            seconds = (end - start + 1) / 30
            if seconds < 0.2 or seconds > 3:
                add(name, label, "review", f"Frames {start}-{end}: {seconds:.2f} s (under 0.2 s or over 3 s)")

        # Compare this segment with the one before it (skip the first segment).
        if i > 0:
            previous_end = segments[i - 1]["ranges"][0]["end"]
            pair = labels[i - 1] + " -> " + label
            # Check 4: adjacent segments may share one frame, but not more.
            overlap = previous_end - start + 1
            if overlap > 1:
                add(name, label, "ERROR: overlap", f"{pair}: overlap of {overlap} frames (end {previous_end}, next start {start})")
            # Check 5: count unlabeled frames between the two segments.
            gap = start - previous_end - 1
            if gap > 0:
                add(name, label, "gap", f"{pair}: {gap} frame(s), {gap / 30:.2f} s (frames {previous_end + 1}-{start - 1})")

# Print each result and count the types.
counts = {"error": 0, "gap": 0, "review": 0}
for row in results:
    print(f"[{row[2]}] {row[0]} | {row[1] or 'all labels'} | {row[3]}")
    if row[2].startswith("ERROR"):
        counts["error"] = counts["error"] + 1
    else:
        counts[row[2]] = counts[row[2]] + 1

if len(results) == 0:
    print("No results to report.")
print(f"Episodes: {len(episodes)} | Segments: {total}")
print(f"Errors: {counts['error']} | Gaps (allowed): {counts['gap']} | Review: {counts['review']}")

# Save the results. This replaces the previous output file.
output = folder / "qa_check_output.csv"
# newline="" prevents extra blank lines on Windows.
with open(output, "w", encoding="utf-8", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["episode", "label", "check", "detail"])
    writer.writerows(results)
print("Saved:", output)
