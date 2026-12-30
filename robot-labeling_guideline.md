# Labeling Guideline v1

## Scope
Temporal subtask labeling for the first 20 episodes of [lerobot/svla_so101_pickplace](https://huggingface.co/datasets/lerobot/svla_so101_pickplace) (Apache-2.0), labeled in Label Studio at 30 fps. An SO-101 robot arm picks up a LEGO brick and places it into a transparent box.

Order: reach → grasp → move → place_release → return.

## Labels
Examples below are from `episode_000005`.

| Label | Starts when | Ends when | Example (frames) |
|---|---|---|---|
| `reach` | The arm starts moving toward the brick | The gripper is in position at the brick, just before it starts to close | 48-95 |
| `grasp` | The open gripper starts closing on the brick | The gripper holds the brick steadily and stops adjusting | 96-110 |
| `move` | The arm starts moving while holding the brick | The arm reaches the placement position | 111-153 |
| `place_release` | The arm stops at the placement position and starts putting the brick down | The brick has been put down, just before the arm starts moving back | 154-162 |
| `return` | The arm starts moving back | The arm is fully back in its starting position and stops | 163-207 |

## Boundary rules
1. **Visible actions only.** Describe only what is visible. Left and right refer to the screen. Example: `episode_000005`, `move`, frames 111-136: the arm carries the brick toward the left of the screen.
2. **Frame counting.** Start and end frames are both included. Duration in seconds = (end - start + 1) / 30. Example: `episode_000001`, `return`, frames 196-238 = 43 frames.
3. **Continuous actions.** When one action continues directly into the next, start the next segment on the following frame. Example: `episode_000005`, `reach` ends at frame 95 and `grasp` starts at frame 96.
4. **Overlap.** Adjacent segments may share at most one frame. An overlap of more than one frame must be corrected. Example of an allowed overlap: `episode_000000`, `reach` ends at frame 157 and `grasp` starts at frame 157.
5. **Gaps between actions.** Frames between the end of one action and the start of the next are left unlabeled, whether the arm is paused, swaying slightly, or the gap is only a few frames. These frames are not part of either action and need no description. Example: `episode_000010`, frames 91-95 between `reach` and `grasp`.
6. **Before and after the task.** Leave frames before the first action and after the last action unlabeled. Example: `episode_000005`, frames before 48 and after 207.
7. **Interruptions within an action.** If the arm adjusts or briefly pauses in the middle of one action and then continues the same action, keep it inside that segment instead of splitting it. Example: `episode_000002`, the gripper briefly pauses above the brick around frames 69-74 and then shifts left to finish positioning, so frames 28-88 stay one `reach` segment.
8. **Unclear boundaries.** If a boundary is unclear or the brick is hidden, check a few frames before and after, choose the closest frame, and record the episode and frame number for QA review. Example: `episode_000019`, `reach` to `grasp` at frames 74-75: the white finger hides part of the brick and neighboring frames look almost the same.

## QA checklist
- Each episode has `reach`, `grasp`, `move`, `place_release`, and `return` in that order.
- No two segments overlap by more than one frame.
- Each segment starts when its action starts. Gaps between segments are allowed.
- Record each issue with the episode, frame numbers, and reason.
