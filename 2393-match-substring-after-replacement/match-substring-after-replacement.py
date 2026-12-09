from collections import defaultdict
class Solution:

  def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
    can_replace = defaultdict(set)
    for old_ch, new_ch in mappings:
      can_replace[old_ch].add(new_ch)

    n, m = len(s), len(sub)
    for start in range(n - m + 1):
      matched = True
      for j in range(m):
        target = s[start + j]
        curr = sub[j]
        if curr != target and target not in can_replace[curr]:
          matched = False
          break
      if matched:
        return True

    return False