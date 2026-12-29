# Robot Subtask Labeling (SO-101 Pick-and-Place)

Temporal subtask labeling and QA workflow for 20 robot pick-and-place episodes, done in Label Studio.

## Data
- Source: [lerobot/svla_so101_pickplace](https://huggingface.co/datasets/lerobot/svla_so101_pickplace) (Apache-2.0), first 20 episodes
- Task in the videos: an SO-101 robot arm picks up a LEGO brick and places it into a transparent box
- Each video is about 10 seconds, converted to H.264 at 30 fps

## Labels
Each episode is split into 5 consecutive subtasks:

| Label | Definition |
|---|---|
| `reach` | Arm starts moving toward the brick until the gripper is around it |
| `grasp` | Gripper closes on the brick and lifts it |
| `move` | Arm carries the brick toward the box |
| `place_release` | Brick is lowered into the box and the gripper opens |
| `return` | Arm moves back to its rest position |

Rule: if the arm visibly pauses between two subtasks, the pause is left unlabeled instead of being merged into either subtask.

## Results (20 episodes, 100 segments)
| Label | Segments | Mean duration (s) | Min (s) | Max (s) |
|---|---|---|---|---|
| reach | 20 | 1.86 | 1.40 | 2.63 |
| grasp | 20 | 0.49 | 0.30 | 0.83 |
| move | 20 | 1.32 | 1.10 | 1.67 |
| place_release | 20 | 0.37 | 0.20 | 0.63 |
| return | 20 | 1.43 | 1.03 | 1.93 |

- All 20 episodes follow the same order: reach -> grasp -> move -> place_release -> return
- Start and end frames are both included. Duration in seconds = (end - start + 1) / 30, matching the duration shown in Label Studio
- Adjacent segments are contiguous when the next segment starts one frame after the previous segment ends
- Of 80 transitions between segments, 69 are contiguous. 4 share a single boundary frame, and 5 leave 1-2 frames unlabeled; these 9 transitions are pending visual review
- Two episodes (`episode_000010`, `episode_000018`) contain confirmed pauses between `reach` and `grasp`, with 5 and 10 unlabeled frames (about 0.17 s and 0.33 s), left unlabeled by rule

## Files
- `annotations_20.json`: Label Studio JSON-MIN export (segment boundaries are frame numbers at 30 fps)
- `annotations_20.csv`: Label Studio CSV export
- `Robo-label-*.jpeg`: screenshots of each labeled episode

## Tools
Label Studio 1.23.2 (TimelineLabels on video), Python 3.13

## Next steps
- Write a labeling guideline with examples for each boundary rule
- QA review of all episodes and an error summary
- Python script to compute label statistics automatically
