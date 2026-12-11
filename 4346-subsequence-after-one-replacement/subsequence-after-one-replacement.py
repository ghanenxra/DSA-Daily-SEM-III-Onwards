class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        m = len(s)
        n = len(t)

        if m > n:
            return False

        si = 0
        ti = 0
        while si < m and ti < n:
            if s[si] == t[ti]:
                si += 1
            ti += 1
        if si == m:
            return True


        pref = [-1] * m
        ti = 0
        for i in range(m):
            while ti < n and t[ti] != s[i]:
                ti += 1
            if ti < n:
                pref[i] = ti
                ti += 1
            else:
                break
                
        suff = [-1] * m
        ti = n - 1
        for i in range(m - 1, -1, -1):
            while ti >= 0 and t[ti] != s[i]:
                ti -= 1
            if ti >= 0:
                suff[i] = ti
                ti -= 1
            else:
                break

   
        for i in range(m):
            if i == 0:
                left_ok = True
                left_pos = -1
            else:
                left_ok = pref[i - 1] != -1
                left_pos = pref[i - 1]

            if i == m - 1:
                right_ok = True
                right_pos = n
            else:
                right_ok = suff[i + 1] != -1
                right_pos = suff[i + 1]

            if left_ok and right_ok and (right_pos - left_pos) >= 2:
                return True

        return False