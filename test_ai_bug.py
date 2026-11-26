from bug3_logic import find_max

def test_normal_case():
    assert find_max([70, 85, 60, 95]) == 95

def test_maximum_at_first_position():
    assert find_max([95, 85, 70, 60]) == 95

def test_maximum_at_middle_position():
    assert find_max([70, 95, 85, 60]) == 95

def test_maximum_at_last_position():
    assert find_max([10, 20, 30]) == 30

def test_single_element():
    assert find_max([50]) == 50
