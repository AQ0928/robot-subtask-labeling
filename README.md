# Robot Subtask Labeling (SO-101 Pick-and-Place)

Temporal subtask labeling and QA workflow for 20 robot pick-and-place episodes, done in Label Studio, with a written guideline, Python and SQL analysis, and a QA review.

## Data
- Source: [lerobot/svla_so101_pickplace](https://huggingface.co/datasets/lerobot/svla_so101_pickplace) (Apache-2.0), first 20 episodes
- Task in the videos: an SO-101 robot arm picks up a LEGO brick and places it into a transparent box
- Each video is about 10 seconds, converted to H.264 at 30 fps

## Labels
Each episode is split into 5 consecutive subtasks. Full definitions and boundary rules with examples are in [`robot-labeling_guideline.md`](robot-labeling_guideline.md).

| Label | Definition |
|---|---|
| `reach` | Arm starts moving toward the brick until the gripper is in position, just before it closes |
| `grasp` | Gripper closes on the brick until it holds the brick steadily |
| `move` | Arm carries the brick to the placement position |
| `place_release` | Brick is put down and released |
| `return` | Arm moves back until it stops at its starting position |

Rule: frames where the arm pauses or only sways slightly between two subtasks are left unlabeled.

## Results (20 episodes, 100 segments, after QA fixes)
| Label | Segments | Mean duration (s) | Min (s) | Max (s) |
|---|---|---|---|---|
| reach | 20 | 1.90 | 1.43 | 2.63 |
| grasp | 20 | 0.50 | 0.37 | 0.83 |
| move | 20 | 1.32 | 1.10 | 1.67 |
| place_release | 20 | 0.37 | 0.20 | 0.63 |
| return | 20 | 1.44 | 1.07 | 1.93 |

- All 20 episodes follow the same order: reach -> grasp -> move -> place_release -> return
- Start and end frames are both included. Duration in seconds = (end - start + 1) / 30
- Of 80 transitions between segments, 70 are contiguous, 4 share a single boundary frame, and 6 leave frames unlabeled (five of 1-2 frames, and one of 8 frames in `episode_000018` between `reach` and `grasp`)

## QA review
A spot check of 12 segments found 7 boundaries that needed correcting. All 7 corrections made segments longer, mostly by moving the start of `reach` earlier. The corrections were applied in Label Studio and the statistics above were re-run. Details are in [`QA_report.md`](QA_report.md) and [`qa_results.csv`](qa_results.csv).

## Files
- `robot-labeling_guideline.md`: labeling guideline v1 with an example for each rule
- `annotations_20.json`: Label Studio JSON-MIN export (segment boundaries are frame numbers at 30 fps)
- `annotations_20.csv`: the same annotations in CSV
- `stats.py`: Python script that computes count, mean, min and max duration per label
- `sql_tool.py` and `queries.sql`: load the annotations into SQLite and run analysis queries (filtering, GROUP BY statistics, longest and shortest episodes)
- `QA_report.md` and `qa_results.csv`: QA review report and per-segment results
- `Robo-label-*.jpeg`: screenshots of each labeled episode

## Tools
Label Studio 1.23.2 (TimelineLabels on video), Python 3.13, SQLite
