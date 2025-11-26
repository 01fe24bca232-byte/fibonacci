from fibonacci_program import fibonacci_sum

def test_get_fibonacci_sum():
    n = 10
    expected_output = 88

    assert fibonacci_sum(n) == expected_output