"""
Checks distributions, creates histograms, and
runs correlation checks on tract data.
"""

import geopandas as gpd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
from clean_data import OUTPUT_PATH

sns.set_theme()

COLS = [
        "Spanish_limited_percent",
        "AAPI_limited_percent",
        "hearing_difficulty_percent"
        ]


def plot_hist(df: gpd.GeoDataFrame) -> None:
    """
    Creates and saves histograms for Spanish, AAPI, and
    hearing difficulty shares.
    """
    for col in COLS:
        fig, ax = plt.subplots()
        sns.histplot(data=df, x=col, ax=ax)
        ax.set_title(f"Distribution of {col}")
        ax.set_xlabel(col)
        ax.set_ylabel("Number of Tracts")
        fig.savefig(f"plots/{col}_hist.png")
        plt.close(fig)


def print_zero_count_shares(df: gpd.GeoDataFrame) -> None:
    """
    Prints how many tracts have a 0% share.
    """
    for col in COLS:
        zeros = df[df[col] == 0]
        print(f"{col} zeros: {len(zeros)}")


def correlation_tests(df: gpd.GeoDataFrame, language_col: str) -> None:
    """
    Computes Pearson and Spearman correlations between given language
    group against the hearing difficulty percent data.
    """
    x = df[language_col]
    y = df["hearing_difficulty_percent"]
    pearson_corr = stats.pearsonr(x, y)
    spearman_corr = stats.spearmanr(x, y)
    print(f"Current: {language_col}")
    print(f"Pearson r = {pearson_corr[0]}, p = {pearson_corr[1]}")
    print(f"Spearman rho = {spearman_corr[0]}, p = {spearman_corr[1]}")


def test_nonzero_spearman(df: gpd.GeoDataFrame, language_col: str):
    """
    Computes Spearman's correlation without any 0% shares
    to check if that changes correlation.
    """
    nonzero_tracts = df[df[language_col] > 0]
    spearman_corr = stats.spearmanr(
        nonzero_tracts[language_col],
        nonzero_tracts["hearing_difficulty_percent"]
    )
    return spearman_corr


def main() -> None:
    """
    Generates and saves histograms, prints skew, zero counts,
    and correlations.
    """
    df = gpd.read_file(OUTPUT_PATH)
    plot_hist(df)
    print_zero_count_shares(df)
    print(df[COLS].skew())
    correlation_tests(df, "Spanish_limited_percent")
    correlation_tests(df, "AAPI_limited_percent")

    spanish_nonzero_spearman = test_nonzero_spearman(
        df,
        "Spanish_limited_percent"
        )
    print(f"""Spanish nonzero rho = {spanish_nonzero_spearman[0]},
          p = {spanish_nonzero_spearman[1]}""")
    aapi_nonzero_spearman = test_nonzero_spearman(
        df,
        "AAPI_limited_percent"
        )
    print(f"""AAPI nonzero rho = {aapi_nonzero_spearman[0]},
          p = {aapi_nonzero_spearman[1]}""")


if __name__ == "__main__":
    main()
