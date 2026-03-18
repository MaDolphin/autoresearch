from hr_autoresearch.utils.ids import make_id


def test_make_id_is_unique_across_fast_calls():
    first = make_id("exp")
    second = make_id("exp")

    assert first != second
