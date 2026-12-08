# The H-index measures a researcher's publications and citations.

# A researcher has an H-index of h if:
# - They have at least h papers.
# - Each of those papers has at least h citations.
# Sort citations in descending order. At each position, check whether the current paper has enough citations to support an H-index of that size.
class Solution:
    def hIndex(self, citations: List[int]) -> int:
        citations.sort(reverse=True)

        for i in range(len(citations)):
            # i + 1 papers must each have at least i + 1 citations
            if citations[i] < i + 1:
                return i

        return len(citations)

# Time Complexity: O(n log n) - Sorting takes O(n log n).
# Space Complexity: O(1) auxiliary space, assuming in-place sorting.