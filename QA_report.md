# QA Review Report: Robot Subtask Labels (v1)

**Dataset:** first 20 episodes of lerobot/svla_so101_pickplace, 100 segments, 5 labels (reach, grasp, move, place_release, return), 30 fps
**Reviewer:** Anthony Qiu | **Date:** 2026-12-31 | **Guideline:** Labeling Guideline v1

## 1. Method
1. **Automated checks on all 100 segments** (SQL + Python): label order, overlaps, gaps between segments, duration outliers.
2. **Manual spot check of 12 segments** in Label Studio, chosen from duration outliers, segments next to gaps, and one boundary flagged as unclear in the guideline. For each, the start and end frames were compared with the guideline definitions, checking 1–2 frames on each side.
3. **Fix and re-run:** corrections were applied in Label Studio, re-exported, and the statistics were re-run with `stats.py` and `queries.sql`.

## 2. Results
**Automated checks (before fixes):** all 20 episodes follow the order reach → grasp → move → place_release → return. No segments overlap by more than one frame. 7 gaps of 1–10 frames were found; gaps are allowed by rule 5.

**Manual spot check:** 12 segments reviewed: 5 confirmed correct, 7 corrected (58%).

| Episode | Label | Before | After | Reason |
|---|---|---|---|---|
| episode_000009 | reach | 36-77 | 35-77 | gripper already moving slowly |
| episode_000010 | reach | 27-90 | 27-93 | arm still moving in the gap |
| episode_000010 | grasp | 96-104 | 94-104 | grasp starts right after reach |
| episode_000010 | return | 159-189 | 159-190 | arm settles back at frame 190 |
| episode_000016 | reach | 27-69 | 18-69 | start frame too late |
| episode_000017 | reach | 57-113 | 48-113 | start frame too late |
| episode_000018 | grasp | 94-105 | 92-105 | grasp starts earlier |

**After fixes:** 6 gaps remain. Mean durations changed slightly: reach 1.86 → 1.90 s, grasp 0.49 → 0.50 s, return 1.43 → 1.44 s; move and place_release are unchanged.

## 3. Findings
- **Every correction made a segment longer.** No label was wrong. My original boundaries were too tight: I tended to wait for clear motion before marking a start.
- **4 of 7 corrections are reach,** two of them 9 frames (0.3 s) late. The start of reach is the hardest boundary because the arm begins moving slowly.
- **Slight sway vs. real motion is the main judgment call.** It decides whether frames belong to an action or stay as an unlabeled gap.

## 4. Recommendations
1. Re-check the start frame of `reach` in all 20 episodes, since this is where most errors cluster.
2. Add to the guideline: "reach starts at the first frame the arm moves toward the brick, even if slowly; sway without direction is not a start", with an example frame pair.
3. Updated the rule 5 example in the guideline, because the old example gap (episode_000010, frames 91-95) was removed in this review.
