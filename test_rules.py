from rules import can_approve_leave, leave_status


def test_tc1_one_false():
    result = can_approve_leave(True, True, False)  # arrange & act
    assert result is False  # assert


def test_tc2_all_true():
    result = can_approve_leave(True, True, True)  # arrange & act
    assert result is True  # assert


def test_tc3_all_blocked():
    result = leave_status(False, True)  # arrange & act
    assert result == "blocked"  # assert


def test_tc4_all_approved():
    result = leave_status(True, True)  # arrange & act
    assert result == "approved"  # assert
# No comments well done: approved by product owned & Q/A ENG, discussed with team members 
