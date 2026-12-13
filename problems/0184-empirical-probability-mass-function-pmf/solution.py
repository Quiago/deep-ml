def empirical_pmf(samples):
    """
    Given an iterable of integer samples, return a list of (value, probability)
    pairs sorted by value ascending.
    """
    # TODO: Implement the function
    elements = {i:0 for i in set(samples)}
    var = []
    for i in samples:
        if not i in var:
            var.append(i)
            elements[i] += 1
        else:
            elements[i] += 1 

    return [(k, v/len(samples)) for k,v in elements.items()] if len(samples) else []