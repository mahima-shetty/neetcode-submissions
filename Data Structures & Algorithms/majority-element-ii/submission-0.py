class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        count = defaultdict(int)

        for num in nums:
            count[num] += 1
            if len(count) <= 2:
                continue


            NEW_count = defaultdict(int)
            for n, c in count.items():
                if c>1:
                    NEW_count[n] = c - 1
            count = NEW_count

        res = []

        for num in count:
            if nums.count(num) > len(nums)//3:
                res.append(num)


        return res
