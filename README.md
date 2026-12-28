# 🚀 Big O Notation — Python DSA

> **Learn how algorithms behave as the size of the input grows.**  
> A beginner-friendly guide with Python code, graphs, visual explanations, and examples.

![3D illustration of five different growth patterns](images/cover.png)

*An original 3D illustration of growing workloads. The numerical graphs below show the actual mathematical growth patterns.*

## 📚 Table of contents

- [What is Big O notation?](#what-is-big-o-notation)
- [All five complexities at a glance](#all-five-complexities-at-a-glance)
- [O(1) — Constant time](#constant-time)
- [O(log n) — Logarithmic time](#logarithmic-time)
- [O(n) — Linear time](#linear-time)
- [O(n²) — Quadratic time](#quadratic-time)
- [O(2ⁿ) — Exponential time](#exponential-time)
- [Time vs. space complexity](#time-vs-space-complexity)
- [How to calculate Big O](#how-to-calculate-big-o)
- [Practice questions](#practice-questions)

---

## What is Big O notation?

Big O notation is a way to describe how an algorithm's **time** or **memory** requirements grow when the input size increases.

For example, imagine you have a list of student marks:

```python
marks = [88, 72, 95, 61, 77]
```

- Accessing the first mark needs one direct lookup.
- Finding the highest mark may require checking every mark.
- Comparing every mark with every other mark needs many more comparisons.

When the list grows from 5 items to 5,000 items, the amount of work may grow differently for each algorithm.

**What does `n` mean?** It is the size of the input. If there are 100 marks in a list, then `n = 100`.

**What do the graphs show?**

- **X-axis (input size):** how many items we have.
- **Y-axis (relative work):** how the amount of work grows.
- The curves show mathematical growth models, not actual time in seconds or exact Python operation counts.

Technically, Big O describes an **asymptotic upper bound**. In DSA interviews, we often use it to describe how an algorithm scales in the worst case. When a bound is tight, we can also write it using Θ (Theta).

## All five complexities at a glance

![All five Big O curves shown on both linear and logarithmic scales](images/all-in-one.png)

The left graph shows how quickly exponential growth takes over. The right graph puts the flat constant line and smaller growth patterns on a logarithmic Y-axis so that all five can be distinguished.

| Complexity | Name | Visual pattern | Python example | Growth |
|:---:|---|---|---|---|
| 🟢 **O(1)** | Constant | Flat line | Access a list index | Same amount of work |
| 🔹 **O(log n)** | Logarithmic | Gentle rise | Binary search | Grows very slowly |
| 🔵 **O(n)** | Linear | Straight rise | Linear search | Grows with input |
| 🟠 **O(n²)** | Quadratic | Steep curve | Two complete nested loops | Grows quickly |
| 🔴 **O(2ⁿ)** | Exponential | Very steep curve | Recursive include/exclude | Doubles per extra item |

### What if the input gets bigger?

The table uses the ideal mathematical growth functions as simple examples, not actual measured execution counts.

| Input size (`n`) | `1` | `log₂(n)` | `n` | `n²` | `2ⁿ` |
|---:|---:|---:|---:|---:|---:|
| 4 | 1 | 2 | 4 | 16 | 16 |
| 8 | 1 | 3 | 8 | 64 | 256 |
| 16 | 1 | 4 | 16 | 256 | 65,536 |
| 32 | 1 | 5 | 32 | 1,024 | 4,294,967,296 |

**Key observation:** As input size becomes large, O(1) and O(log n) scale much better than O(n²) and O(2ⁿ). The right complexity still depends on the problem and its constraints.

---

<a name="constant-time"></a>

## 1. O(1) — Constant time

![Constant time: a flat curve and a 3D visual of accessing one element](images/constant.png)

### Simple explanation

The algorithm does a fixed amount of work, no matter how many input items you have.

**Real-life example:** You know the exact seat number of your friend in a cinema. You go directly to that seat instead of checking every seat.

### Python example — Access the first mark

```python
marks = [88, 72, 95, 61, 77]

first_mark = marks[0]

print(first_mark)  # 88
```

### How it works

| Input size | What the algorithm does |
|---:|---|
| 5 marks | Access index 0 |
| 100 marks | Access index 0 |
| 10,000 marks | Access index 0 |

Python lists support direct indexing. It doesn't need to loop through the list to get the first item.

- **Time complexity:** O(1)
- **Auxiliary space complexity:** O(1)
- **Other examples:** checking whether a fixed-size integer is even; assigning a variable; accessing an array element using its index.

**Remember:** Fixed work → O(1). It doesn't have to literally be one operation.

---

<a name="logarithmic-time"></a>

## 2. O(log n) — Logarithmic time

![Logarithmic time: a slowly rising curve and 3D blocks showing repeated halving](images/logarithmic.png)

### Simple explanation

At every step, the algorithm reduces the remaining input by a fixed fraction — often half.

**Real-life example:** Finding a name in an alphabetically sorted phone book by opening the middle page and deciding which half to search next.

### Python example — Binary search

Binary search requires a **sorted** list.

```python
def find_name(names, target):
    left = 0
    right = len(names) - 1

    while left <= right:
        middle = (left + right) // 2

        if names[middle] == target:
            return middle

        elif names[middle] < target:
            left = middle + 1

        else:
            right = middle - 1

    return -1


names = ["Ayesha", "Diya", "Sneha", "Zara"]
target = "Sneha"

result = find_name(names, target)

if result != -1:
    print("Found at index:", result)
else:
    print("Not found")

# Output: Found at index: 2
```

### Python syntax to remember

- `len(names) - 1`: index of the last item (Python starts counting at 0).
- `// 2`: integer division to get a valid middle index.
- `return middle`: immediately ends the function and returns the index.
- `return -1`: a convention for a target that was not found.

### Dry run

We are searching for `"Sneha"`.

| Step | Left | Right | Middle | Name at middle | Decision |
|---:|---:|---:|---:|---|---|
| 1 | 0 | 3 | 1 | Diya | Search the right half |
| 2 | 2 | 3 | 2 | Sneha | Return index 2 |

The algorithm doesn't check every name. Each unsuccessful comparison eliminates roughly half of the remaining search interval.

For 8 items, repeatedly halving the input looks like:

```text
8 → 4 → 2 → 1
```

There are 3 halvings. A standard binary search may also check the final candidate, so its exact comparison count is not always simply log₂(n).

- **Worst-case time complexity:** O(log n)
- **Best-case time complexity:** O(1), if the middle element is the target immediately.
- **Auxiliary space complexity:** O(1), because this version is iterative.
- **Other examples:** repeatedly dividing a number by 2; searching a balanced binary search tree.

**Remember:** Half the search space on each step → O(log n).

---

<a name="linear-time"></a>

## 3. O(n) — Linear time

![Linear time: a straight diagonal curve and eight 3D blocks representing eight visits](images/linear.png)

### Simple explanation

The amount of work grows in proportion to the input size. If there are 10 items, you may check 10; if there are 100 items, you may check 100.

**Real-life example:** Finding a student's paper in an unsorted pile of exam papers by reading names one at a time.

### Python example — Linear search

```python
def find_paper(papers, name):
    for paper in papers:
        if paper == name:
            return True

    return False


papers = ["Anita", "Bharat", "Karan", "Diya", "Esha"]
search_name = "Karan"

result = find_paper(papers, search_name)

if result:
    print("Paper found")
else:
    print("Paper not found")

# Output: Paper found
```

A `for paper in papers` loop visits one value at a time. `return True` exits as soon as a match is found; `return False` runs only after all papers are checked.

### Dry run

| Step | Paper checked | Does it match Karan? |
|---:|---|---|
| 1 | Anita | No |
| 2 | Bharat | No |
| 3 | Karan | Yes — return True |

If the target is the last paper or is missing, the loop may need to check all `n` papers.

- **Worst-case time complexity:** O(n)
- **Best-case time complexity:** O(1), when the first paper matches.
- **Auxiliary space complexity:** O(1)
- **Other examples:** finding the maximum or minimum value, summing a list, traversing a linked list.

**Remember:** Visit each element once in the worst case → O(n).

---

<a name="quadratic-time"></a>

## 4. O(n²) — Quadratic time

![Quadratic time: a steep curve and a 3D four-by-four grid of 16 pairs](images/quadratic.png)

### Simple explanation

The algorithm performs work for every combination of two input items. A common pattern is a loop inside another loop where both loops run `n` times.

**Real-life example:** Imagine checking every student's result against every student's result in a class.

### Python example — Count all ordered pairs

```python
def count_pairs(numbers):
    count = 0

    for first in numbers:
        for second in numbers:
            count += 1

    return count


numbers = [10, 20, 30, 40]

print(count_pairs(numbers))  # 16
```

This intentionally simple example visits all ordered pairs, including pairs of an item with itself. If we only needed the count, we could calculate `len(numbers) ** 2` directly.

### Dry run

| Outer loop | Inner loop visits | Work |
|---|---|---:|
| 10 | 10, 20, 30, 40 | 4 |
| 20 | 10, 20, 30, 40 | 4 |
| 30 | 10, 20, 30, 40 | 4 |
| 40 | 10, 20, 30, 40 | 4 |
| **Total** | | **16 = 4 × 4** |

With `n` items, the inner loop runs `n` times for each of the `n` outer-loop iterations. The total is `n × n = n²`.

- **Time complexity:** O(n²)
- **Auxiliary space complexity:** O(1), since only a counter is stored.
- **Other examples:** brute-force pair comparisons and the worst-case time of bubble sort.

**Remember:** Two full nested loops over the same input → O(n²).

---

<a name="exponential-time"></a>

## 5. O(2ⁿ) — Exponential time

![Exponential time: a rapidly rising curve and a 3D binary decision tree](images/exponential.png)

### Simple explanation

Each additional input item can double the number of possible choices. This can happen in recursive algorithms that explore both branches of a decision for every item.

**Real-life example:** When planning what to pack for a trip, every item can be included or excluded. Adding one item doubles the number of possible selections.

### Python example — Subset sum using recursion

Can we choose some numbers from a list whose sum is equal to a target?

```python
def has_subset_sum(numbers, target, index=0):
    if index == len(numbers):
        return target == 0

    # Choice 1: include the current number.
    include = has_subset_sum(
        numbers, target - numbers[index], index + 1
    )

    # If a solution exists, stop exploring.
    if include:
        return True

    # Choice 2: exclude the current number.
    return has_subset_sum(numbers, target, index + 1)


numbers = [2, 4, 8]

print(has_subset_sum(numbers, 7))   # False
print(has_subset_sum(numbers, 10))  # True (2 + 8)
```

### How it works

For every number, the algorithm decides to include it or exclude it. With 3 numbers, there are 8 possible subsets:

```text
{}
{2}
{4}
{8}
{2, 4}
{2, 8}
{4, 8}
{2, 4, 8}
```

The target 7 cannot be formed, so in this example both recursive branches are explored all the way to the leaves. There are 2³ = 8 candidate subsets and 15 total calls in the complete binary recursion tree.

- **Worst-case time complexity:** O(2ⁿ), assuming constant-time arithmetic and comparisons.
- **Auxiliary space complexity:** O(n), because the recursive call stack can grow to depth `n`.
- **Other examples:** brute-force subset exploration and some unoptimized recursive search algorithms.

**Remember:** Two branches at each of n levels → O(2ⁿ) in the worst case.

> ⚠️ Exponential algorithms may work for small inputs, but become expensive quickly. Returning early, memoization, pruning, or dynamic programming can help when the problem permits.

---

## Time vs. space complexity

| Type | The question to ask |
|---|---|
| **Time complexity** | How does the work grow as `n` grows? |
| **Space complexity** | How does memory usage grow as `n` grows? |
| **Auxiliary space** | How much extra memory does the algorithm use, excluding the original input? |

For example:

```python
def copy_numbers(numbers):
    result = []

    for number in numbers:
        result.append(number)

    return result
```

- Time: O(n) — one pass over the input.
- Extra space: O(n) — the new list grows with the input.

In contrast, linear search uses O(n) time in the worst case but only O(1) auxiliary space. Memory used by returned output is included in this example's extra-space analysis.

## How to calculate Big O

### A simple approach for DSA interviews

1. Identify what `n` represents.
2. Count how many times your loops or recursive calls run.
3. Combine the work of sequential steps or nested steps.
4. Drop constant multipliers and lower-order terms.
5. State the tight time and auxiliary-space bounds for the relevant case.

| Pattern | Example | Simplified complexity |
|---|---|---|
| Fixed work | 5 assignments | O(1) |
| Halving input | `n = n // 2` until it reaches 1 | O(log n) |
| One complete loop | `n` visits | O(n) |
| Two separate complete loops | `n + n = 2n` | O(n) |
| Two complete nested loops | `n × n = n²` | O(n²) |
| Mixed loops | `n² + 3n + 5` | O(n²) |
| Branching recursion | 2 choices at each of `n` levels | O(2ⁿ) |

**Important:** Two nested loops are not automatically O(n²). If one loop runs a constant number of times or an inner loop halves a value, count the actual iterations.

### Example — Two separate loops vs. nested loops

```python
numbers = [1, 2, 3, 4]

# O(n) + O(n) = O(n)
for number in numbers:
    print(number)

for number in numbers:
    print(number)

# O(n) × O(n) = O(n²)
for first in numbers:
    for second in numbers:
        print(first, second)
```

The examples above assume standard DSA analysis: comparing bounded-size values, arithmetic on ordinary small integers, and printing each fixed-size value are treated as constant-time operations. Operations on arbitrarily large integers, long strings, and output can add costs.

### Interview tip

Don't just say “this is O(n).” Explain why.

> "This algorithm checks each element at most once. In the worst case, it checks all n elements, so its time complexity is O(n). It only stores a fixed number of variables, so its auxiliary space complexity is O(1)."

---

## Practice questions

Try to identify the complexity before revealing the answers.

### Q1. Direct list access

```python
numbers = [10, 20, 30, 40]
print(numbers[2])
```

<details>
<summary>Show answer</summary>

**O(1)** — A list index is accessed directly.
</details>

### Q2. Repeated division

```python
def divide_by_two(n):
    while n > 1:
        n //= 2
```

<details>
<summary>Show answer</summary>

**O(log n)** for positive integers — The value is halved every iteration under the usual unit-cost arithmetic model.
</details>

### Q3. Find the total

```python
def total(numbers):
    result = 0

    for number in numbers:
        result += number

    return result
```

<details>
<summary>Show answer</summary>

**O(n)** time and **O(1)** auxiliary space — The loop visits each number once, using one accumulator.
</details>

### Q4. All pairs

```python
def all_pairs(numbers):
    for i in range(len(numbers)):
        for j in range(len(numbers)):
            print(numbers[i], numbers[j])
```

<details>
<summary>Show answer</summary>

**O(n²)** — The outer loop runs n times and the inner loop also runs n times per outer iteration.
</details>

### Q5. Two recursive branches

```python
def explore(n):
    if n <= 0:
        return

    explore(n - 1)
    explore(n - 1)
```

<details>
<summary>Show answer</summary>

**O(2ⁿ)** time and **O(n)** auxiliary stack space — A full binary recursion tree of depth n is explored.
</details>

---

## Run the Python examples

All five examples are available in [examples/big_o_examples.py](examples/big_o_examples.py). No external libraries are needed.

```bash
python examples/big_o_examples.py
```

## What's next?

After learning these five core patterns, explore **O(n log n)** (such as merge sort), **O(n³)**, and **O(n!)**, then practice recognizing these patterns in arrays, strings, hash maps, linked lists, and recursion.

---

*Written as part of my Python DSA learning journey, adapted from my handwritten Big O notes.*
