"""
Tests rq3.py top-quartile and overlap functions.
"""

import pandas as pd
from rq3 import find_top_quartile_tracts, get_overlap

SPANISH_TEST_CUTOFF = 3.0
AAPI_TEST_CUTOFF = 10.0
HEARING_TEST_CUTOFF = 10.0


def create_test_data() -> pd.DataFrame:
    """
    Creates test DataFrame of six of the tracts that 
    met the 75th percentile cutoff to test the functions
    that find the top-quartile and overlap in rq3.py.
    """
    test_df = pd.DataFrame()
    test_df["GEOID"] = [
        "53033030203",
        "53033000602",
        "53033022205",
        "53033011802",
        "53033029208",
        "53033030007",
    ]

    test_df["Spanish_limited_percent"] = [
        (21 / 446) * 100,
        (2 / 513) * 100,
        (62 / 412) * 100,
        (26 / 610) * 100,
        (16 / 230) * 100,
        0.0,
    ]

    test_df["AAPI_limited_percent"] = [
        (143 / 446) * 100,
        (23 / 513) * 100,
        (88 / 412) * 100,
        (61 / 610) * 100,
        (27 / 230) * 100,
        (22 / 180) * 100,
    ]

    test_df["hearing_difficulty_percent"] = [
        (100 / 439) * 100,
        (110 / 513) * 100,
        (13 / 412) * 100,
        (63 / 610) * 100,
        (23 / 230) * 100,
        (45 / 180) * 100,
    ]

    return test_df


def test_find_top_quartile_tracts(df: pd.DataFrame) -> None:
    """
    Tests the find_top_quartile_tracts in rq3.py and asserts that
    the function identified the right tracts.
    """
    spanish_data = find_top_quartile_tracts(
        df, "Spanish_limited_percent", SPANISH_TEST_CUTOFF, HEARING_TEST_CUTOFF
    )
    assert list(spanish_data["GEOID"]) == [
        "53033030203",
        "53033011802",
        "53033029208"
        ]

    aapi_data = find_top_quartile_tracts(
        df, "AAPI_limited_percent", AAPI_TEST_CUTOFF, HEARING_TEST_CUTOFF
    )
    assert list(aapi_data["GEOID"]) == [
        "53033030203",
        "53033011802",
        "53033029208",
        "53033030007",
    ]


def test_get_overlap(df: pd.DataFrame) -> None:
    """
    Tests the get_overlap function in rq3.py and asserts
    that the right tracts were marked as overlap.
    """
    spanish_data = find_top_quartile_tracts(
        df, "Spanish_limited_percent", SPANISH_TEST_CUTOFF, HEARING_TEST_CUTOFF
    )
    aapi_data = find_top_quartile_tracts(
        df, "AAPI_limited_percent", AAPI_TEST_CUTOFF, HEARING_TEST_CUTOFF
    )
    overlap = get_overlap(spanish_data, aapi_data)

    assert list(overlap["GEOID"]) == [
        "53033030203",
        "53033011802",
        "53033029208"
        ]


def main() -> None:
    """
    Runs tests on rq3.py functions and prints if
    the tests were successful.
    """
    df = create_test_data()
    test_find_top_quartile_tracts(df)
    test_get_overlap(df)
    print("All RQ3 tests passed.")


if __name__ == "__main__":
    main()
