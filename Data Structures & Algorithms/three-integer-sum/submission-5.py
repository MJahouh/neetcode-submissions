from collections import Counter

class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        hashmap = Counter(nums)
        seen = set(nums)
        values = sorted(seen)
        res = []

        n = len(values)

        for i in range(n):
            a = values[i]

            if a > 0:
                break

            for j in range(i, n):
                b = values[j]
                c = -a - b

                if c < b:
                    break

                if c not in seen:
                    continue

                if a == b == c and hashmap[a] < 3:
                    continue

                if a == b != c and hashmap[a] < 2:
                    continue

                if a != b == c and hashmap[b] < 2:
                    continue

                res.append([a, b, c])

        return res