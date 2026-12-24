class Solution:
    def appealSum(self, s: str) -> int:
        last_seen = {}
        current_appeal = 0
        total_appeal = 0

        for i in range(len(s)):
            ch = s[i]
            prev_index = -1
            if ch in last_seen:
                prev_index = last_seen[ch]

            current_appeal = current_appeal + (i - prev_index)
            total_appeal = total_appeal + current_appeal
            last_seen[ch] = i

        return total_appeal