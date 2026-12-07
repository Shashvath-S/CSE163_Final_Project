"""
Runs the files in order for this project.
"""

import rq3_test
import rq3
import download_acs
import clean_data
import test_data
import test_clean_data
import create_plots
import validity
import os


def main() -> None:
    """
    Executes the full process of this project: downloading, cleaning,
    testing, and graphing the data.
    """
    print("1. Fetch and Download data")
    if (os.path.exists("data/b16004_raw.csv") and
            os.path.exists("data/b18102_raw.csv")):
        print("Using saved CSVs, skipping fetching and download from ACS API.")
    else:
        download_acs.main()
    print("2. Clean data")
    clean_data.main()
    print("3. Test Cleaning Logic of data")
    test_clean_data.main()
    print("4. Test Data against Hand Picked data")
    test_data.main()
    print("5. Create Plots")
    create_plots.main()
    print("6. Check Validity of data")
    print("End of Research Questions 1 and 2 Code.")
    validity.main()
    print("7. Run Research Question 3 Code.")
    rq3.main()
    print("8. Check Research Question 3 Code.")
    rq3_test.main()
    print("All code ran successfully!")


if __name__ == "__main__":
    main()
