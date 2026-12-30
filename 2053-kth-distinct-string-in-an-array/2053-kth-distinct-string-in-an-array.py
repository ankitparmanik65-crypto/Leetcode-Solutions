class Solution:
  def kthDistinct(self, arr: List[str], k: int) -> str:
    # Count occurrences of every string
    counts = Counter(arr)

    # Iterate through the array in original order
    for s in arr:
      if counts[s] == 1:
        k -= 1
        if k == 0:
          return s

    return ""
