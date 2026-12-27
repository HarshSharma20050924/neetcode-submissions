class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        p = 1
        c = 0
        for k in nums:
            if k == 0:
                c += 1
            else:
                p *= k

        if c > 1:
            return [0] * len(nums)

        res = []
        for i in nums:
            if c == 1:
                res.append(p if i == 0 else 0)
            else:
                res.append(p // i)
        return res