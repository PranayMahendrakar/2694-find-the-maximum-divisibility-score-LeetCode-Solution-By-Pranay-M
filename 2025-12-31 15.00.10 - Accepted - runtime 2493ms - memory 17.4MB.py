class Solution:
    def maxDivScore(self, nums: List[int], divisors: List[int]) -> int:
        max_score = -1
        result = min(divisors)
        for d in divisors:
            score = sum(1 for n in nums if n % d == 0)
            if score > max_score or (score == max_score and d < result):
                max_score = score
                result = d
        return result