class Solution:
    def quickSort(self, pairs: List[Pair]) -> List[Pair]:
        self.quickSortHelper(pairs, 0, len(pairs) - 1)
        return pairs

    # This must line up with def quickSort
    def quickSortHelper(self, pairs, start, end):
        # Zero or one element is already sorted
        if start >= end:
            return

        left = start

        # Get the final element, not pairs(end)
        pivot = pairs[end]

        # Move values smaller than the pivot to the left
        for i in range(start, end):
            if pairs[i].key < pivot.key:
                pairs[left], pairs[i] = pairs[i], pairs[left]
                left += 1

        # Put the pivot into its sorted position
        pairs[left], pairs[end] = pairs[end], pairs[left]

        # Sort the sections on both sides
        self.quickSortHelper(pairs, start, left - 1)
        self.quickSortHelper(pairs, left + 1, end)