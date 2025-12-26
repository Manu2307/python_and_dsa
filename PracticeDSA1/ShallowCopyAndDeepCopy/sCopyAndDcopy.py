"""
✅ Shallow Copy – Definition
A shallow copy creates a new object, but does not copy the inner (nested) objects.
Instead, it just copies references to the nested objects.
So if the nested object is changed, both the original and the copy will be affected.

✅ Deep Copy – Definition
A deep copy creates a new object and also copies all nested objects inside it.
So the original and the copy are completely independent — changes in one do not affect the other.

🧠 Key Point:
Shallow copy = new outer object, same inner objects

Deep copy = new outer object, new inner objects too
"""



"""
Perfect questions! Let’s go step by step and explain clearly how shallow and deep copy behave for different data types like:

Simple types (int, str)

Nested types (list, dict, set, tuple)

✅ First: For Simple Data (like int, str, float, bool, char, etc.)
These are immutable — which means you can’t change them in-place.

Example:
python
Copy
Edit
import copy

a = 5
b = copy.copy(a)

b = 100  # changing b

print(a)  # 5 ← no change!
print(b)  # 100
✅ Works same for both shallow and deep copy
✅ Safe — no link between them
✅ Even deep copy is useless here

Same goes for:

python
Copy
Edit
a = "hello"
b = copy.copy(a)
b = "world"

print(a)  # "hello"
✅ Now: For Lists, Dicts, Sets, Tuples — how it works?
Let’s check one by one:

🟦 1. Shallow Copy of a List
python
Copy
Edit
import copy

a = [[1, 2], [3, 4]]
b = copy.copy(a)

b[0][0] = 100  # Changing inner list

print(a)  # [[100, 2], [3, 4]] ← original affected
🔸 Shallow copy works only on outer list, inner list is linked.

🟨 2. Shallow Copy of a Dict
python
Copy
Edit
a = {'x': [1, 2], 'y': [3, 4]}
b = copy.copy(a)

b['x'][0] = 100

print(a)  # {'x': [100, 2], 'y': [3, 4]} ← original affected
✅ Outer dict is copied
❌ Inner list is still shared

🟩 3. Shallow Copy of a Set
python
Copy
Edit
a = {1, 2, 3}
b = copy.copy(a)

b.add(4)

print(a)  # {1, 2, 3}
print(b)  # {1, 2, 3, 4}
✅ Safe — sets don’t usually contain mutable nested stuff
✅ But if set contains a mutable object, then shallow copy will share that object

🟪 4. Shallow Copy of a Tuple
Tuples are immutable, but...

python
Copy
Edit
a = ([1, 2], [3, 4])
b = copy.copy(a)

b[0][0] = 100

print(a)  # ([100, 2], [3, 4]) ← inner list changed!
❗ Even though tuple is immutable, if it holds mutable items, they are still shared in shallow copy.

🟢 Deep Copy for All Above
Deep copy makes everything separate — including inner data.

Example for List:
python
Copy
Edit
a = [[1, 2], [3, 4]]
b = copy.deepcopy(a)

b[0][0] = 100

print(a)  # [[1, 2], [3, 4]] ← safe
Same for:

Dict:
python
Copy
Edit
a = {'x': [1, 2]}
b = copy.deepcopy(a)

b['x'][0] = 99

print(a)  # {'x': [1, 2]}
Tuple with mutable elements:
python
Copy
Edit
a = ([1, 2], [3, 4])
b = copy.deepcopy(a)

b[0][0] = 99

print(a)  # ([1, 2], [3, 4]) ← not affected
"""