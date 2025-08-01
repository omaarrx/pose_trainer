import pytest
from analysis import process_squat_sequence


def test_squat_fsm_rep_count():
    # Simulated sequence of knee angles crossing thresholds
    # Format: (frame_id, landmarks), where landmarks is mock (x, y, z, visibility) for each keypoint
    # We'll patch analyze_video's inner logic to bypass pose estimation and directly test FSM

    from pose_trainer.analysis import process_squat_sequence

    # Sequence: down -> up -> down -> up == 2 reps
    knee_angles = [170, 85, 170, 80, 165]

    # Run the FSM over mock angles
    rep_count, state_sequence = process_squat_sequence(knee_angles)

    assert rep_count == 2
    assert state_sequence == ['up', 'down', 'up', 'down', 'up']
