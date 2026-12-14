"""
https://www.codewars.com/kata/5174a4c0f2769dd8b1000003

Finish the solution so that it sorts the passed in array of numbers. If the function passes in an empty array or null/nil value then it should return an empty array.

For example:

solution([1,2,3,10,5]) # should return [1,2,3,5,10]
solution(None) # should return []
"""


def solution(nums: list | None) -> list:
    if nums is None:
        return []
    len_nums = len(nums)
    for i in range(len_nums):
        for j in range(len_nums - 1):
            if nums[j] > nums[j+1]:
                nums[j], nums[j+1] = nums[j+1], nums[j]
    return nums


if __name__ == '__main__':
    solution([1, 8, 12, 2, 3, 10, 5])
