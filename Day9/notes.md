# Day 9 – Python Problem-Solving Practice

**Status:** Completed and confirmed.  
**GitHub folder:** `day9/` with `notes.md` and `practice.py`.

This day was structured coding practice within the Python Foundations phase. The exercises below record the problems covered, the reasoning, and representative solutions.

## 1. Lists and dictionaries

### 1. Sum even numbers
**Idea:** An even number has remainder 0 when divided by 2. Add only those values to an accumulator.
```python
numbers = [10, 15, 20, 25, 30]
total = 0
for num in numbers:
    if num % 2 == 0:
        total += num
print(total)  # 60
```

### 2. Find the largest number
**Idea:** Start with the first list value, not zero, so an all-negative list also works.
```python
numbers = [12, 45, 7, 89, 34, 67]
largest = numbers[0]
for num in numbers:
    if num > largest:
        largest = num
print(largest)  # 89
```

### 3. Count even and odd numbers
**Idea:** Check each value with `% 2`; increment exactly one counter.
```python
numbers = [10, 15, 20, 25, 30, 35, 40]
even_count = odd_count = 0
for num in numbers:
    if num % 2 == 0:
        even_count += 1
    else:
        odd_count += 1
print(even_count, odd_count)  # 4 3
```

### 4. Reverse a list using indexes
**Idea:** Use a descending `range`; the stop value is exclusive.
```python
numbers = [10, 20, 30, 40, 50]
result = []
for i in range(len(numbers) - 1, -1, -1):
    result.append(numbers[i])
print(result)  # [50, 40, 30, 20, 10]
```

### 5. Second-largest distinct number
**Idea:** Keep the largest and second-largest values. Ignore duplicate copies of the largest.
```python
numbers = [10, 45, 20, 85, 65, 85, 30]
largest = second = float("-inf")
for num in numbers:
    if num > largest:
        second = largest
        largest = num
    elif num < largest and num > second:
        second = num
print(second)  # 65
```
If `second` remains negative infinity, there is no second distinct value.

### 6. Remove duplicates, preserving order
**Idea:** Append a value only if it has not already been added.
```python
numbers = [10, 20, 10, 30, 20, 40, 50, 30]
result = []
for num in numbers:
    if num not in result:
        result.append(num)
print(result)  # [10, 20, 30, 40, 50]
```

### 7. Count number frequency
**Idea:** A dictionary maps each distinct value to its count.
```python
numbers = [10, 20, 10, 30, 20, 10, 40]
frequency = {}
for num in numbers:
    if num in frequency:
        frequency[num] += 1
    else:
        frequency[num] = 1
print(frequency)  # {10: 3, 20: 2, 30: 1, 40: 1}
```

### 8. Common elements of two lists
**Idea:** Compare values with nested loops; avoid adding duplicates to the result.
```python
a = [10, 20, 30, 40, 50]
b = [30, 40, 50, 60, 70]
common = []
for x in a:
    for y in b:
        if x == y and x not in common:
            common.append(x)
print(common)  # [30, 40, 50]
```

### 9. Find missing values in a known range
**Idea:** Generate the expected range and test which values are absent.
```python
numbers = [1, 2, 3, 5, 6, 8, 10]
missing = []
for n in range(1, 11):
    if n not in numbers:
        missing.append(n)
print(missing)  # [4, 7, 9]
```

### 10. Move zeros to the end
**Idea:** Collect non-zero values in order, count zeros, then append that many zeros.
```python
numbers = [0, 10, 0, 20, 30, 0, 40]
result = []
zero_count = 0
for num in numbers:
    if num != 0:
        result.append(num)
    else:
        zero_count += 1
for _ in range(zero_count):
    result.append(0)
print(result)  # [10, 20, 30, 40, 0, 0, 0]
```

### 11. First non-repeating list element
**Idea:** Count first, then scan the original list to preserve its order.
```python
numbers = [10, 20, 10, 30, 20, 40, 30]
freq = {}
for n in numbers:
    freq[n] = freq.get(n, 0) + 1
for n in numbers:
    if freq[n] == 1:
        print(n)  # 40
        break
```

### 12. Pairs with a target sum
**Idea:** The inner loop starts at `i + 1`, preventing self-pairs and duplicate reversed pairs.
```python
numbers = [2, 4, 3, 5, 7, 8, 1]
target = 9
for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        if numbers[i] + numbers[j] == target:
            print(numbers[i], numbers[j])
# (2, 7), (4, 5), (8, 1)
```
Nested loops take O(n²) time.

### 13. Most frequent element
**Idea:** Build a frequency dictionary, then track the key with the highest count.
```python
numbers = [1, 2, 3, 2, 4, 2, 5, 3, 3, 3]
freq = {}
for n in numbers:
    freq[n] = freq.get(n, 0) + 1
most_frequent = None
highest_count = 0
for n, count in freq.items():
    if count > highest_count:
        most_frequent, highest_count = n, count
print(most_frequent, highest_count)  # 3 4
```

### 14. Intersection without duplicates
**Idea:** Add a value only if it appears in both lists and is not already in the output.
```python
a = [1, 2, 2, 3, 4, 5]
b = [2, 2, 3, 5, 5, 6]
result = []
for x in a:
    if x in b and x not in result:
        result.append(x)
print(result)  # [2, 3, 5]
```

### 15. Rotate a list right by k
**Idea:** The last k values move to the front. Use modulo so k larger than list length is handled.
```python
numbers = [10, 20, 30, 40, 50]
k = 7 % len(numbers)
first, last = [], []
for i in range(len(numbers)):
    if i < len(numbers) - k:
        first.append(numbers[i])
    else:
        last.append(numbers[i])
print(last + first)  # [40, 50, 10, 20, 30]
```

## 2. Number-based problems

### 16. Reverse a number
**Idea:** `% 10` extracts the last digit; `// 10` removes it. Shift the result left by multiplying by 10.
```python
n = 12345
rev = 0
while n > 0:
    digit = n % 10
    rev = rev * 10 + digit
    n //= 10
print(rev)  # 54321
```

### 17. Palindrome number
**Idea:** Save the original, reverse the number, then compare.
```python
n = 12321
original = n
rev = 0
while n > 0:
    rev = rev * 10 + n % 10
    n //= 10
print(original == rev)  # True
```

### 18. Sum digits
**Idea:** Repeatedly extract and add the last digit.
```python
n = 12345
total = 0
while n > 0:
    total += n % 10
    n //= 10
print(total)  # 15
```

### 19. Count digits
**Idea:** Each integer division by 10 removes one digit; handle zero as a special case.
```python
n = 987654
temp = abs(n)
count = 1 if temp == 0 else 0
while temp > 0:
    count += 1
    temp //= 10
print(count)  # 6
```

### 20–21. Largest and smallest digit
**Idea:** Extract each digit and update the best value found.
```python
n = 58391
temp = n
largest, smallest = 0, 9
while temp > 0:
    digit = temp % 10
    if digit > largest:
        largest = digit
    if digit < smallest:
        smallest = digit
    temp //= 10
print(largest, smallest)  # 9 1
```

### 22. Digit frequency
**Idea:** Use each extracted digit as a dictionary key.
```python
n = 1223334444
freq = {}
while n > 0:
    digit = n % 10
    freq[digit] = freq.get(digit, 0) + 1
    n //= 10
print(freq)  # {4: 4, 3: 3, 2: 2, 1: 1}
```

## 3. String problems

### 23. Longest word
**Idea:** Split the sentence and keep the longest word seen.
```python
sentence = "Python is powerful for Generative AI development"
longest = ""
for word in sentence.split():
    if len(word) > len(longest):
        longest = word
print(longest)  # development
```

### 24. Count vowels
**Idea:** Test each character against a string containing uppercase and lowercase vowels.
```python
text = "Generative AI Engineer"
vowels = "aeiouAEIOU"
count = 0
for char in text:
    if char in vowels:
        count += 1
print(count)  # 11
```

### 25. Anagram check
**Idea:** Two strings are anagrams if their character-frequency dictionaries are equal.
```python
a, b = "listen", "silent"
fa, fb = {}, {}
for ch in a:
    fa[ch] = fa.get(ch, 0) + 1
for ch in b:
    fb[ch] = fb.get(ch, 0) + 1
print(fa == fb)  # True
```

### 26. First repeated character
**Idea:** A set stores characters already visited; the first one found in the set is the answer.
```python
text = "programming"
seen = set()
for ch in text:
    if ch in seen:
        print(ch)  # r
        break
    seen.add(ch)
```

### 27. First non-repeating character
**Idea:** Count all characters, then scan the original string in order.
```python
text = "swiss"
freq = {}
for ch in text:
    freq[ch] = freq.get(ch, 0) + 1
for ch in text:
    if freq[ch] == 1:
        print(ch)  # w
        break
```

### 28. Group words by first letter
**Idea:** Use the first character as the dictionary key and a list of matching words as its value.
```python
words = ["apple", "ant", "banana", "ball", "cat", "car"]
groups = {}
for word in words:
    first = word[0]
    if first in groups:
        groups[first].append(word)
    else:
        groups[first] = [word]
print(groups)
# {'a': ['apple', 'ant'], 'b': ['banana', 'ball'], 'c': ['cat', 'car']}
```

### 29. Sort words by length without sort()
**Idea:** Repeatedly find the shortest remaining word, append it to the output, and remove it from the working list.
```python
words = ["python", "AI", "machine", "data", "engineering"]
working = words.copy()
result = []
while working:
    shortest = working[0]
    for word in working:
        if len(word) < len(shortest):
            shortest = word
    result.append(shortest)
    working.remove(shortest)
print(result)  # ['AI', 'data', 'python', 'machine', 'engineering']
```

### 30. Second-highest distinct character frequency
**Idea:** Find the highest frequency, then the greatest frequency strictly below it. Print every character tied at that second distinct frequency.
```python
text = "programming"
freq = {}
for ch in text:
    freq[ch] = freq.get(ch, 0) + 1
highest = 0
second = 0
for count in freq.values():
    if count > highest:
        highest = count
for count in freq.values():
    if second < count < highest:
        second = count
print("Second distinct frequency:", second)  # 1
for ch, count in freq.items():
    if count == second:
        print(ch, count)  # p, o, a, i, n each occur once
```
For `programming`, `r`, `g`, and `m` all tie at 2. The next distinct frequency is 1.

### 31. First missing positive integer
**Idea:** Start at 1 and increase until the candidate is not in the list.
```python
numbers = [3, 4, -1, 1]
missing = 1
while missing in numbers:
    missing += 1
print(missing)  # 2
```
This straightforward membership-check solution can take O(n²) time.

### 32. Longest consecutive sequence length
**Idea:** For each value, keep checking whether the next integer exists and count the run.
```python
numbers = [100, 4, 200, 1, 3, 2]
longest = 0
for num in numbers:
    current = num
    count = 1
    while current + 1 in numbers:
        current += 1
        count += 1
    if count > longest:
        longest = count
print(longest)  # 4
```
The run `1, 2, 3, 4` has length 4. This simple version may repeat work and has O(n²) worst-case time.

### 33. Longest substring without repeating characters
**Idea:** Sliding window. Store each character's latest index. If a repeated character is still inside the current window, move the start just past its previous index.
```python
text = "abcabcbb"
start = 0
longest = 0
seen = {}
for i, char in enumerate(text):
    if char in seen and seen[char] >= start:
        start = seen[char] + 1
    seen[char] = i
    longest = max(longest, i - start + 1)
print(longest)  # 3
```
Time complexity: O(n).

## 4. Sliding-window and array reasoning

### 34. Maximum sum of a subarray of size k
**Idea:** Sum the first window once. When sliding, subtract the outgoing value and add the incoming value.
```python
numbers = [2, 1, 5, 1, 3, 2]
k = 3
current = sum(numbers[:k])
best = current
for i in range(k, len(numbers)):
    current = current - numbers[i-k] + numbers[i]
    if current > best:
        best = current
print(best)  # 9
```
Time complexity: O(n).

### 35. Minimum sum of a subarray of size k
**Idea:** Same window update, but retain the smallest sum.
```python
numbers = [4, 2, 1, 7, 8, 1, 2]
k = 3
current = sum(numbers[:k])
best = current
for i in range(k, len(numbers)):
    current = current - numbers[i-k] + numbers[i]
    if current < best:
        best = current
print(best)  # 7
```

### 36. Equilibrium index
**Idea:** The right sum equals total sum minus left sum minus the current value.
```python
numbers = [1, 3, 5, 2, 2]
total = sum(numbers)
left = 0
for i in range(len(numbers)):
    right = total - left - numbers[i]
    if left == right:
        print(i)  # 2
        break
    left += numbers[i]
else:
    print("No equilibrium index")
```
Time complexity: O(n).

## 5. Searching

### 37. Linear search
**Idea:** Check every item until the target is found. Works on unsorted data; worst-case O(n).
```python
numbers = [10, 25, 30, 45, 50, 65]
target = 45
found = False
for i in range(len(numbers)):
    if numbers[i] == target:
        print("Found at index:", i)  # 3
        found = True
        break
if not found:
    print("Not found")
```

### 38. Binary search
**Idea:** Requires sorted data. Check the middle and discard the half that cannot contain the target. O(log n).
```python
numbers = [5, 10, 15, 20, 25, 30, 35, 40]
target = 25
low, high = 0, len(numbers) - 1
found = False
while low <= high:
    mid = (low + high) // 2
    if numbers[mid] == target:
        print("Found at index:", mid)  # 4
        found = True
        break
    elif numbers[mid] < target:
        low = mid + 1
    else:
        high = mid - 1
if not found:
    print("Not found")
```

## 6. Sorting

### 39. Bubble sort
**Idea:** Compare adjacent elements and swap when out of order. Each pass moves a large remaining value to the end. Average/worst O(n²).
```python
numbers = [5, 3, 8, 4, 2]
for i in range(len(numbers)):
    for j in range(len(numbers) - 1 - i):
        if numbers[j] > numbers[j+1]:
            numbers[j], numbers[j+1] = numbers[j+1], numbers[j]
print(numbers)  # [2, 3, 4, 5, 8]
```

### 40. Selection sort
**Idea:** Find the smallest value in the unsorted section and swap it into the next correct position. Average/worst O(n²).
```python
numbers = [64, 25, 12, 22, 11]
for i in range(len(numbers)):
    min_index = i
    for j in range(i + 1, len(numbers)):
        if numbers[j] < numbers[min_index]:
            min_index = j
    numbers[i], numbers[min_index] = numbers[min_index], numbers[i]
print(numbers)  # [11, 12, 22, 25, 64]
```

### 41. Insertion sort
**Idea:** Keep the left side sorted. Shift larger values right and insert the current key into the gap. Worst O(n²), best O(n) on already sorted input.
```python
numbers = [5, 3, 8, 4, 2]
for i in range(1, len(numbers)):
    key = numbers[i]
    j = i - 1
    while j >= 0 and numbers[j] > key:
        numbers[j+1] = numbers[j]
        j -= 1
    numbers[j+1] = key
print(numbers)  # [2, 3, 4, 5, 8]
```

## 7. Day 9 coding assessment – 10 worked questions

1. **Second-largest distinct number:** track two values; ignore duplicate largest. `[10,45,20,85,65,85,30]` → `65`.
2. **Missing number in 1..8:** check each candidate with `in`. `[1,2,3,5,6,7,8]` → `4`.
3. **Character frequency:** dictionary counts each character in `"generativeai"`.
4. **First non-repeating character:** count first, scan original order. `"swiss"` → `w`.
5. **Move zeros:** collect non-zeros then append counted zeros. `[0,1,0,3,12,0,5]` → `[1,3,12,5,0,0,0]`.
6. **Target-sum pairs:** nested loops with second index starting at `i+1`. Target 9 → `(2,7)`, `(4,5)`, `(8,1)`.
7. **Most frequent element:** count then find largest frequency. `[1,2,3,2,4,2,5,3,3,3]` → element `3`, count `4`.
8. **Binary search:** sorted list, `low`, `high`, `mid`. Target 25 → index `4`.
9. **Bubble sort:** `[9,4,7,1,6,2]` → `[1,2,4,6,7,9]`.
10. **Longest word:** split sentence and compare lengths. `"Python is powerful for Generative AI development"` → `"development"`.

**Assessment record:** All ten questions were covered with worked solutions. This records completion of the walkthrough, not a verified independent test score.

## 8. Interview questions and answers

**Q1. What is linear search?** It checks values one by one. Worst-case time: O(n).

**Q2. What is binary search?** It repeatedly halves a sorted search range. Time: O(log n); input must be sorted.

**Q3. Why use a dictionary for frequency counting?** It maps each distinct item to its count and provides efficient average-case key lookup.

**Q4. What is a sliding window?** A technique for processing a contiguous range while moving its boundaries, often avoiding repeated calculations.

**Q5. How does Bubble Sort work?** It repeatedly compares adjacent elements and swaps out-of-order pairs.

**Q6. How does Selection Sort work?** It selects the smallest value in the unsorted section and places it next.

**Q7. How does Insertion Sort work?** It inserts each next value into the correct position in the sorted left portion.

**Q8. What is time complexity?** A description of how algorithm work grows as input size grows.

**Q9. Why start the inner pair loop at `i + 1`?** To avoid self-pairs and duplicate reversed pairs.

**Q10. Why scan the original list after counting frequencies?** To return the first unique item in original appearance order.

## 9. Self-test questions

1. Modify largest-number logic to handle all-negative values.
2. Find the third-largest distinct number without sorting.
3. Count words in a sentence.
4. Remove duplicate characters while preserving order.
5. Find every missing value in a range.
6. Rotate a list left by k positions.
7. Find the first repeated number in a list.
8. Make linear search return `-1` if absent.
9. Explain why binary search requires sorted input.
10. Trace one full Bubble Sort pass.
11. Explain shifting in Insertion Sort versus swapping in Bubble Sort.
12. Find a maximum subarray sum for a different k.
13. Find all characters tied for highest frequency.
14. Explain the difference between second character and second distinct frequency.
15. State the time complexities of the three sorting algorithms.

## 10. Completion checklist

- [x] List and dictionary problem-solving
- [x] Number-based coding
- [x] String-based coding
- [x] Frequency counting and grouping
- [x] Sliding-window practice
- [x] Linear and binary search
- [x] Bubble, Selection, and Insertion Sort
- [x] Ten assessment questions reviewed with solutions
- [x] Day 9 confirmed complete

**Next:** Resume paused Day 8 with the unfinished `json.loads()` exercise, then learn CSV handling.
