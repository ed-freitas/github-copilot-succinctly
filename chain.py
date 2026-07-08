from typing import List, Optional, Tuple


def find_two_sum(nums: List[int], target: int) -> Optional[Tuple[int, int]]:
    """
    Find two numbers in ``nums`` that add up to ``target``.

    Parameters
    ----------
    nums : List[int]
        The list of integers to search.
    target : int
        The target sum to find.

    Returns
    -------
    Optional[Tuple[int, int]]
        A tuple containing the two matching numbers if found, otherwise ``None``.

    Notes
    -----
    This uses a hash set for $O(n)$ average-time lookup, which is more efficient
    than brute force $O(n^2)$ or sorting-based approaches $O(n \log n)$.
    """
    seen = set()

    for num in nums:
        complement = target - num
        if complement in seen:
            return (complement, num)
        seen.add(num)

    return None
