Robot Subtask Labeling (SO-101 Pick-and-Place)
Temporal subtask labeling and QA workflow for 20 robot pick-and-place episodes, done in Label Studio.

Data
Source: lerobot/svla_so101_pickplace (Apache-2.0), first 20 episodes
Task in the videos: an SO-101 robot arm picks up a LEGO brick and places it into a transparent box
Each video is about 10 seconds, converted to H.264 at 30 fps
Labels
Each episode is split into 5 consecutive subtasks:

Label	Definition
reach	Arm starts moving toward the brick until the gripper is around it
grasp	Gripper closes on the brick and lifts it
move	Arm carries the brick toward the box
place_release	Brick is lowered into the box and the gripper opens
return	Arm moves back to its rest position
Rule: if the arm visibly pauses between two subtasks, the pause is left unlabeled instead of being merged into either subtask.

Results (20 episodes, 100 segments)
Label	Segments	Mean duration (s)	Min (s)	Max (s)
reach	20	1.83	1.37	2.60
grasp	20	0.46	0.27	0.80
move	20	1.29	1.07	1.63
place_release	20	0.34	0.17	0.60
return	20	1.40	1.00	1.90
All 20 episodes follow the same order: reach → grasp → move → place_release → return
No overlapping segments
Two episodes (episode_000010, episode_000018) contain a short pause (about 0.2 s and 0.37 s) between reach and grasp, left unlabeled by rule
Files
annotations_20.json: Label Studio JSON-MIN export (segment boundaries are frame numbers at 30 fps)
annotations_20.csv: Label Studio CSV export
Robo-label-*.jpeg: screenshots of each labeled episode
Tools
Label Studio 1.23.2 (TimelineLabels on video), Python 3.13

Next steps
Write a labeling guideline with examples for each boundary rule
QA review of all episodes and an error summary
Python script to compute label statistics automatically
