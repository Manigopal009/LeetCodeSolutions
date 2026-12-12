from typing import List


class Solution:

  def maxProduct(self, nums: List[int]) -> int:
    m1 = 0
    m2 = 0

    for x in nums:
      val = abs(x)
      if val >= m1:
        m2 = m1
        m1 = val
      elif val > m2:
        m2 = val

    return m1 * m2 * 100_000