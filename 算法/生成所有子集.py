import itertools

def get_sun(nums):
    all_subets = []
    for i in range(len(nums) + 1):
        for subet in itertools.combinations(nums,i):
            all_subets.append(list(subet))
    print(all_subets)

if __name__ == '__main__':
    nums = [1,2,3,4]
    get_sun(nums)