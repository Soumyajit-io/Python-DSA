# CREATE
d = {}
d = {"a": 1, "b": 2}

# ACCESS
d["a"]
d.get("a")
d.get("a", 0)

# ADD / UPDATE
d["a"] = 10
d.update({"b": 20})

# DELETE
del d["a"]
d.pop("a")
d.pop("a", None)
d.popitem()

# CLEAR
d.clear()

# SIZE
len(d)

# CHECK KEY
"a" in d
"a" not in d

# KEYS / VALUES / PAIRS
d.keys()
d.values()
d.items()

# LOOP
for key in d:
    ...

for value in d.values():
    ...

for key, value in d.items():
    ...

# COPY
new_d = d.copy()

# MERGE
d3 = d1 | d2
d1.update(d2)

# DEFAULT
d.setdefault("x", 0)

# DICT COMPREHENSION
d = {x: x*x for x in range(10)}

# FREQUENCY
freq[x] = freq.get(x, 0) + 1

# INDEX TRACKING
index[x] = i

# GROUPING
groups.setdefault(key, []).append(value)

# FROM TWO LISTS
d = dict(zip(keys, values))

# SORT BY KEY
sorted(d.items())

# SORT BY VALUE
sorted(d.items(), key=lambda x: x[1])

# COUNTER
from collections import Counter
freq = Counter(nums)