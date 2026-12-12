import numpy as np


def descriptive_statistics(data: list | np.ndarray) -> dict:
    """
    Calculate various descriptive statistics metrics for a given dataset.
    
    Args:
        data: List or numpy array of numerical values
    
    Returns:
        Dictionary containing mean, median, mode, variance, standard deviation,
        percentiles (25th, 50th, 75th), and interquartile range (IQR)
    """
    arr = np.asarray(data)

    p25, p50, p75 = np.percentile(arr, [25, 50, 75])
    values, counts = np.unique(arr, return_counts=True)
    mode = values[np.argmax(counts)]

    return {
        'mean': float(np.mean(arr)),
        'median': float(np.median(arr)),
        'mode': mode.item(),
        'variance': float(np.var(arr)),
        'standard_deviation': float(np.std(arr)),
        '25th_percentile': float(p25),
        '50th_percentile': float(p50),
        '75th_percentile': float(p75),
        'interquartile_range': float(p75 - p25),
    }