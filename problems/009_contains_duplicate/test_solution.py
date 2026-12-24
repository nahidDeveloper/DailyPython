from solution import contains_duplicate

def test_finds_duplicate():
    assert contains_duplicate([1, 2, 3, 1]) is True

def test_two_the_same():
    assert contains_duplicate([5, 5]) is True

def test_none_the_same():
    assert contains_duplicate([0,1,2]) is False

def test_empty_list():
    assert contains_duplicate([]) is False

def test_one_number():
    assert contains_duplicate([7]) is False