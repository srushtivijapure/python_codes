import itertools
import random

# itertools example
print("Permutations of [1, 2, 3]:")
for perm in itertools.permutations([1, 2, 3]):
    print(perm)

# More itertools examples
print("\nUsing tee to duplicate an iterable:")
iterable = [1, 2, 3]
iter1, iter2 = itertools.tee(iterable)
print("First iterator:", list(iter1))
print("Second iterator:", list(iter2))

print("\nCycling through [1, 2, 3]:")
cycled = itertools.cycle([1, 2, 3])
for _ in range(6):
    print(next(cycled))

print("\nChaining [1, 2, 3] and 'ABC':")
chained = itertools.chain([1, 2, 3], 'ABC')
print(list(chained))

# random example
random_number = random.random()
print("\nRandom number between 0 and 1:", random_number)
print("Random number between 10 and 20:", random.randint(10, 20))
print("Random choice from [1, 2, 3, 4, 5]:", random.choice([1, 2, 3, 4, 5]))
print("Random sample from range(1, 10), k=3:", random.sample(range(1, 10), 3))

# Note: random.shuffle() shuffles the list in place and returns None, so it cannot be printed directly
numbers = [1, 2, 3, 4, 5]
random.shuffle(numbers)
print("Shuffled list:", numbers)
