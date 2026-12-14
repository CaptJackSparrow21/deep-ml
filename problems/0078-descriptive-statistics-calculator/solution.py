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
    data = np.asarray(data)
    mean = np.mean(data)
    median = np.median(data)

    values, counts = np.unique(data, return_counts = True)
    mode = int(values[counts == counts.max()].min())

    variance = np.var(data)
    standard_deviation = np.std(data)

    p25, p50, p75 = np.percentile(data, [25, 50, 75])

    iqr = p75 - p25

    return {
        'mean' : round(float(mean), 4),
        'median' : round(float(median), 4),
        'mode' : mode,
        'variance' : round(float(variance), 4),
        'standard_deviation' : round(float(standard_deviation), 4),
        '25th_percentile' : round(float(p25), 4),
        '50th_percentile' : round(float(p50), 4),
        '75th_percentile' : round(float(p75), 4),
        'interquartile_range' : round(float(iqr), 4)
    }








