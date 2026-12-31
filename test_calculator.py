from calculator import add, mul, sum_count

def test_add():
    assert add(1,24) == 25

def test_mul():
   assert mul(2,4) == 8

def test_sum_count():
    assert sum_count(5) == 10
