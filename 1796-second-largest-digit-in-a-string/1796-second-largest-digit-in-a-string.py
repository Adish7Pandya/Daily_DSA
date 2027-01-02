class Solution:
    def secondHighest(self, s: str) -> int:
        a = set()
        for i in s:
            if i.isdigit():
                a.add(int(i))
        ans = sorted(a)
        if len(ans) <2 :
            return -1
        return ans[-2]            