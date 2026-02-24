from fairsharer.fair_sharer import fair_sharer


def test_single_iteration():
    result = fair_sharer([0, 1000, 800, 0], 1)
    assert result == [100.0, 800.0, 900.0, 0]


def test_two_iterations():
    result = fair_sharer([0, 1000, 800, 0], 2)
    assert result == [100.0, 890.0, 720.0, 90.0]


def test_no_iterations():
    result = fair_sharer([10, 20, 30], 0)
    assert result == [10, 20, 30]


def test_all_equal():
    result = fair_sharer([100, 100, 100], 1)
    # total should stay the same after redistribution
    assert sum(result) == 300


def test_wrap_around():
    """Highest value at index 0 should share with last element."""
    result = fair_sharer([1000, 0, 0], 1)
    assert result[0] == 800.0
    assert result[1] == 100.0
    assert result[2] == 100.0


def test_custom_share():
    result = fair_sharer([0, 1000, 0], 1, share=0.25)
    assert result == [250.0, 500.0, 250.0]
