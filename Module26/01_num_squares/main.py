class Q:
    def __init__(self, nums):
        self.nums = nums
        self.current = 0
        self.star = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.current < self.nums + 1:
            n = self.star ** 2
            self.current += 1
            self.star += 1
            return f'{self.star - 1} ** 2 = {n}'


        else:
            raise StopIteration


def q(nums):
    for num in range(nums + 1):
        n = num ** 2
        yield f'{num} ** 2 = {n}'

def my_print(answer):
    for line in answer:
        print(line)

nums = 10
answer = Q(nums)
my_print(answer)
answer2 = q(nums)
my_print(answer2)
answer3 = (f'{num} ** 2 = {num ** 2}' for num in range(nums + 1))
my_print(answer3)