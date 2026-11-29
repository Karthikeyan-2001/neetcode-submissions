class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        tup = ()
        for i in nums:
            if i in tup:
                return True
            tup += (i,)
        return False
        