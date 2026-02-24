def fair_sharer(values, num_iterations, share=0.1):
    """Runs num_iterations of fair sharing.

    In each iteration the highest value in "values" gives a fraction (share)
    to both the left and right neighbor. The leftmost field is considered
    the neighbor of the rightmost field.

    Examples:
        fair_sharer([0, 1000, 800, 0], 1) --> [100, 800, 900, 0]
        fair_sharer([0, 1000, 800, 0], 2) --> [100, 890, 720, 90]

    Args:
        values:
            1D array of values (list or numpy array)
        num_iterations:
            Integer to set the number of iterations
        share:
            Fraction given to each neighbor (default 0.1)

    Returns:
        List with redistributed values after all iterations.
    """
    values_new = list(values)
    n = len(values_new)

    for _ in range(num_iterations):
        # find index of the highest value
        max_idx = values_new.index(max(values_new))
        amount = values_new[max_idx] * share

        # give share to left and right neighbor (wrapping around)
        left = (max_idx - 1) % n
        right = (max_idx + 1) % n

        values_new[max_idx] -= 2 * amount
        values_new[left] += amount
        values_new[right] += amount

    return values_new
