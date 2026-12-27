"""Python cheat sheet: one small example of each everyday tool."""
from collections import Counter, defaultdict

# list: ordered, mutable
nums = [3, 1, 2]
nums.append(5)
print("list:       ", nums, "| last:", nums[-1], "| first two:", nums[:2])

# dict: key -> value lookup
ages = {"Ann": 30, "Bob": 25}
ages["Cat"] = 35
print("dict:       ", ages, "| missing key:", ages.get("Dan", 0))

# set: unique items, fast membership tests
a, b = {1, 2, 3}, {2, 3, 4}
print("set:        ", "both:", a & b, "| either:", a | b, "| only in a:", a - b)

# Counter: count occurrences
letters = Counter("banana")
print("Counter:    ", letters.most_common(2))

# defaultdict: missing keys get a default value
groups = defaultdict(list)
for word in ["apple", "avocado", "blueberry"]:
    groups[word[0]].append(word)
print("defaultdict:", dict(groups))

# sorted(key=...): returns a new list, ordered by a computed value
people = [("Ann", 30), ("Bob", 25), ("Cat", 35)]
print("sorted:     ", sorted(people, key=lambda p: p[1], reverse=True))

# enumerate: index and item together
for i, color in enumerate(["red", "green"], start=1):
    print("enumerate:  ", i, color)

# zip: walk several iterables in parallel (stops at the shortest)
for name, score in zip(["Ann", "Bob"], [90, 85]):
    print("zip:        ", name, score)
