def vector_sum(a: list[int|float], b: list[int|float]) -> list[int|float]:
    # Return the element-wise sum of vectors 'a' and 'b'.
    # If vectors have different lengths, return -1.
    if len(a) == len(b): 
       return [a[element] + b[element] for element in range(len(a))]
    else:
        return -1