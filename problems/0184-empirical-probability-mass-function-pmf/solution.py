def empirical_pmf(samples):
    """
    Given an iterable of integer samples, return a list of (value, probability)
    pairs sorted by value ascending.
    """
    # TODO: Implement the function
    elements = {i:0 for i in sorted(set(samples))}
    size = len(samples)
    for i in samples:
        elements[i] += 1 / size

    return list(elements.items()) if samples else []

print(empirical_pmf([1, 2, 2, 3, 3, 3]))