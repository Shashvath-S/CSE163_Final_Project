"""
Locates tracts in King County in top quartile both Hearing Difficulty
and Spanish or AAPI Limited-English.
"""

import geopandas as gpd
import matplotlib.pyplot as plt
import os
from clean_data import OUTPUT_PATH


def get_top_quartile(data: gpd.GeoDataFrame) -> dict[str, float]:
    """
    Returns 75th percentile of Spanish, AAPI, and Hearing Difficulty
    tracts.
    """
    top_quartile = {}
    top_quartile["Spanish"] = data["Spanish_limited_percent"].quantile(0.75)
    top_quartile["AAPI"] = data["AAPI_limited_percent"].quantile(0.75)
    top_quartile["hearing"] = data["hearing_difficulty_percent"].quantile(0.75)
    return top_quartile


def find_top_quartile_tracts(
    data: gpd.GeoDataFrame,
    language_col: str,
    language_cutoff: float,
    hearing_cutoff: float,
) -> gpd.GeoDataFrame:
    """
    Finds tracts that exceed both language and hearing cutoffs,
    for Spanish and AAPI.
    """
    high_language_tracts = data[language_col] >= language_cutoff
    high_hearing_tracts = data["hearing_difficulty_percent"] >= hearing_cutoff
    return data[high_language_tracts & high_hearing_tracts]


def get_overlap(
    spanish_data: gpd.GeoDataFrame, aapi_data: gpd.GeoDataFrame
) -> gpd.GeoDataFrame:
    """
    Finds overlap between Spanish and Hearing Difficulty tracts and
    AAPI and Hearing Difficulty tracts.
    """
    overlap_data = spanish_data["GEOID"].isin(aapi_data["GEOID"])
    return spanish_data[overlap_data]


def check_top_quartile_results(
    spanish_data: gpd.GeoDataFrame,
    aapi_data: gpd.GeoDataFrame,
    overlap: gpd.GeoDataFrame,
    top_quartile: dict[str, float],
) -> None:
    """
    Asserts that marked and overlapping tracts meet the 75th percentile.
    """
    assert (spanish_data["Spanish_limited_percent"] >=
            top_quartile["Spanish"]).all()
    assert (spanish_data["hearing_difficulty_percent"] >=
            top_quartile["hearing"]).all()
    assert (aapi_data["AAPI_limited_percent"] >=
            top_quartile["AAPI"]).all()
    assert (aapi_data["hearing_difficulty_percent"] >=
            top_quartile["hearing"]).all()
    assert len(overlap) <= min(len(spanish_data), len(aapi_data))


def plot_map(
    data: gpd.GeoDataFrame,
    spanish_data: gpd.GeoDataFrame,
    aapi_data: gpd.GeoDataFrame,
    overlap: gpd.GeoDataFrame,
) -> None:
    """
    Creates and saves a map that marks top-quartile and overlapping tracts.
    """
    fig, ax = plt.subplots(figsize=(10, 10))
    data.plot(ax=ax, color="lightgray", edgecolor="white",
              label="All Other Tracts")
    spanish_data.plot(ax=ax,
                      color="orange",
                      label="Spanish and Hearing Difficulty Top Quartile")
    aapi_data.plot(ax=ax,
                   color="blue",
                   label="AAPI and Hearing Difficulty Top Quartile")
    overlap.plot(ax=ax,
                 color="red",
                 label=("Spanish/AAPI and Hearing Difficulty "
                        "Top Quartile Overlap"))
    ax.set_title(
        """King County Tracts that are Large in Both Limited English
        and Hearing Difficulty Ages 65+"""
    )
    # To make other tracts not be reported first in legend
    handles, labels = ax.get_legend_handles_labels()
    order = [1, 2, 3, 0]

    ax.legend([handles[i] for i in order], [labels[i] for i in order])
    ax.set_axis_off()
    os.makedirs("rq3_figure", exist_ok=True)
    plt.savefig("rq3_figure/map.png", bbox_inches="tight")
    plt.close()


def main() -> None:
    """
    Finds top-quartile tracts, verifies they are top-quartile, and maps
    those tracts.
    """
    tracts = gpd.read_file(OUTPUT_PATH)

    top_quartile = get_top_quartile(tracts)

    spanish_data = find_top_quartile_tracts(
        tracts,
        "Spanish_limited_percent",
        top_quartile["Spanish"],
        top_quartile["hearing"],
    )
    aapi_data = find_top_quartile_tracts(
        tracts, "AAPI_limited_percent",
        top_quartile["AAPI"],
        top_quartile["hearing"]
    )

    overlap = get_overlap(spanish_data, aapi_data)

    print("Total Spanish Top Quartile tracts: ", len(spanish_data))
    print("Total AAPI Top Quartile tracts: ", len(aapi_data))
    print("Overlap of Top Quartile tracts: ", len(overlap))

    check_top_quartile_results(spanish_data, aapi_data, overlap, top_quartile)
    plot_map(tracts, spanish_data, aapi_data, overlap)


if __name__ == "__main__":
    main()
