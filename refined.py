from typing import List, Optional, Tuple


def find_two_sum(nums: List[int], target: int) -> Optional[Tuple[int, int]]:
		"""
		Find two numbers in `nums` that add up to `target` using a single-pass hash-map.

		Parameters
		----------
		nums : List[int]
				The list of integers to search (unsorted).
		target : int
				The target sum to find.

		Returns
		-------
		Optional[Tuple[int, int]]
				A tuple (a, b) where a + b == target if a matching pair exists; otherwise
				``None``.

		Notes
		-----
		Algorithm choice and trade-offs:

		- Brute-force: check all pairs (i, j). Time: O(n^2), Space: O(1).
			Simple but becomes impractical for large lists.

		- Sorting + two-pointer: sort the list then use two pointers to find a pair.
			Time: O(n log n) due to sorting, Space: O(n) if sorting a copy or O(1)
			if sorting in-place. Loses original order and is more work when the
			input is unsorted and you only need one pair.

		- Single-pass hash-map (this implementation): Time: O(n) average-case,
			Space: O(n). Best for unsorted lists when you need a fast, simple solution.

		This implementation stores values seen so far in a set for O(1) average
		membership checks and returns the first matching pair encountered.
		"""

		seen: set[int] = set()

		for value in nums:
				complement = target - value
				if complement in seen:
						# Return complement first to reflect the earlier-seen value.
						return (complement, value)
				seen.add(value)

		return None

