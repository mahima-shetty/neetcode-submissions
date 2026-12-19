class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefixsum = {0:1}
        res =  currsum = 0

        for num in nums:
            currsum += num
            diff = currsum - k

            res += prefixsum.get(diff, 0)
            prefixsum[currsum] = 1+prefixsum.get(currsum, 0)
        
        return res