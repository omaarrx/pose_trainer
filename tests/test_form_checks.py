# test_form_checks.py

from analysis import is_squat_form_good, is_pushup_form_good

def test_is_squat_form_good():
    assert is_squat_form_good({"knee": 95}) is True
    assert is_squat_form_good({"knee": 120}) is False
    assert is_squat_form_good({"hip": 85}) is False  # missing "knee" key

def test_is_pushup_form_good():
    assert is_pushup_form_good({"hip": 160, "shoulder": 160}) is True
    assert is_pushup_form_good({"hip": 130, "shoulder": 160}) is False
    assert is_pushup_form_good({"hip": 160, "shoulder": 120}) is False
    assert is_pushup_form_good({"elbow": 90}) is False  # missing keys
