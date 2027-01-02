import numpy as np


def five_number_summary(x: np.ndarray) -> tuple:
    """
    Returns (minimum, q1, median, q3, maximum) as floats, with quartiles
    from np.percentile's default linear interpolation.
    """
    quartiles = np.percentile(x, [25, 50, 75])
    smallest, largest = x.min(), x.max()
    return tuple(float(v) for v in (smallest, *quartiles, largest))


def box_plot_stats(x: np.ndarray, whisker: float = 1.5) -> dict:
    """
    Returns a dict with keys "q1", "median", "q3", "lower_whisker",
    "upper_whisker" and "outliers". The fences are q1 - whisker * IQR and
    q3 + whisker * IQR. Each whisker ends at the most extreme value of x
    that is inside its fence (inclusive), and "outliers" is a sorted
    array of the values outside the fences.
    """
    _, first, middle, third, _ = five_number_summary(x)

    reach = whisker * (third - first)
    floor, ceiling = first - reach, third + reach

    is_far = (x < floor) | (x > ceiling)
    flagged = np.sort(x[is_far]).astype(float)

    bottom_end = float(x[x >= floor].min())
    top_end = float(x[x <= ceiling].max())

    return {
        "q1": first,
        "median": middle,
        "q3": third,
        "lower_whisker": bottom_end,
        "upper_whisker": top_end,
        "outliers": flagged,
    }
