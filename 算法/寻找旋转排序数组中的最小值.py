

def find_minnums(nums):
    l,r = -1,len(nums)
    # 循环结束时l是最后一个T,r是第一个F
    while l + 1 < r:
        mid = (r + l) // 2
        # mid在T部分
        if nums[mid] > nums[-1]:
            l = mid
        else:
            r = mid
    return nums[r]

nums = [3,4,5,1,2]
print(find_minnums(nums))