# Day 9 – Python Problem-Solving Practice
# Worked code examples from the Day 9 study session.
# Sections are standalone; run one section at a time if desired.

# LISTS / DICTIONARIES
numbers = [10, 15, 20, 25, 30]
total = 0
for num in numbers:
    if num % 2 == 0:
        total += num
print("Even sum:", total)

numbers = [12, 45, 7, 89, 34, 67]
largest = numbers[0]
for num in numbers:
    if num > largest:
        largest = num
print("Largest:", largest)

numbers = [10, 15, 20, 25, 30, 35, 40]
even_count = odd_count = 0
for num in numbers:
    if num % 2 == 0:
        even_count += 1
    else:
        odd_count += 1
print("Even/odd:", even_count, odd_count)

numbers = [10, 20, 30, 40, 50]
reversed_list = []
for i in range(len(numbers) - 1, -1, -1):
    reversed_list.append(numbers[i])
print("Reversed list:", reversed_list)

numbers = [10, 45, 20, 85, 65, 85, 30]
largest = second = float("-inf")
for num in numbers:
    if num > largest:
        second = largest
        largest = num
    elif num < largest and num > second:
        second = num
print("Second-largest distinct:", second)

numbers = [10, 20, 10, 30, 20, 40, 50, 30]
unique = []
for num in numbers:
    if num not in unique:
        unique.append(num)
print("Unique:", unique)

numbers = [10, 20, 10, 30, 20, 10, 40]
frequency = {}
for num in numbers:
    frequency[num] = frequency.get(num, 0) + 1
print("Frequency:", frequency)

a = [10, 20, 30, 40, 50]
b = [30, 40, 50, 60, 70]
common = []
for x in a:
    if x in b and x not in common:
        common.append(x)
print("Common:", common)

numbers = [1, 2, 3, 5, 6, 8, 10]
missing = [n for n in range(1, 11) if n not in numbers]
print("Missing in 1..10:", missing)

numbers = [0, 10, 0, 20, 30, 0, 40]
result, zeros = [], 0
for num in numbers:
    if num == 0:
        zeros += 1
    else:
        result.append(num)
for _ in range(zeros):
    result.append(0)
print("Zeros moved:", result)

numbers = [10, 20, 10, 30, 20, 40, 30]
freq = {}
for num in numbers:
    freq[num] = freq.get(num, 0) + 1
for num in numbers:
    if freq[num] == 1:
        print("First non-repeating number:", num)
        break

numbers = [2, 4, 3, 5, 7, 8, 1]
target = 9
for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        if numbers[i] + numbers[j] == target:
            print("Target pair:", numbers[i], numbers[j])

numbers = [1, 2, 3, 2, 4, 2, 5, 3, 3, 3]
freq = {}
for num in numbers:
    freq[num] = freq.get(num, 0) + 1
most_frequent, highest_count = None, 0
for num, count in freq.items():
    if count > highest_count:
        most_frequent, highest_count = num, count
print("Most frequent:", most_frequent, highest_count)

a = [1, 2, 2, 3, 4, 5]
b = [2, 2, 3, 5, 5, 6]
intersection = []
for x in a:
    if x in b and x not in intersection:
        intersection.append(x)
print("Intersection:", intersection)

numbers = [10, 20, 30, 40, 50]
k = 7 % len(numbers)
first, last = [], []
for i in range(len(numbers)):
    if i < len(numbers) - k:
        first.append(numbers[i])
    else:
        last.append(numbers[i])
print("Rotate right:", last + first)

# NUMBER PROBLEMS
n = 12345
rev = 0
while n > 0:
    rev = rev * 10 + n % 10
    n //= 10
print("Reverse number:", rev)

n = 12321
original, temp, rev = n, n, 0
while temp > 0:
    rev = rev * 10 + temp % 10
    temp //= 10
print("Palindrome:", original == rev)

n = 12345
total = 0
while n > 0:
    total += n % 10
    n //= 10
print("Digit sum:", total)

n = 987654
temp, count = abs(n), 0
if temp == 0:
    count = 1
while temp > 0:
    count += 1
    temp //= 10
print("Digit count:", count)

n = 58391
temp, largest_digit, smallest_digit = n, 0, 9
while temp > 0:
    digit = temp % 10
    if digit > largest_digit:
        largest_digit = digit
    if digit < smallest_digit:
        smallest_digit = digit
    temp //= 10
print("Largest/smallest digit:", largest_digit, smallest_digit)

n = 1223334444
freq = {}
while n > 0:
    digit = n % 10
    freq[digit] = freq.get(digit, 0) + 1
    n //= 10
print("Digit frequency:", freq)

# STRING PROBLEMS
sentence = "Python is powerful for Generative AI development"
longest = ""
for word in sentence.split():
    if len(word) > len(longest):
        longest = word
print("Longest word:", longest)

sentence = "Generative AI Engineer"
vowels = "aeiouAEIOU"
count = 0
for char in sentence:
    if char in vowels:
        count += 1
print("Vowel count:", count)

a, b = "listen", "silent"
fa, fb = {}, {}
for ch in a:
    fa[ch] = fa.get(ch, 0) + 1
for ch in b:
    fb[ch] = fb.get(ch, 0) + 1
print("Anagrams:", fa == fb)

text = "programming"
seen = set()
for ch in text:
    if ch in seen:
        print("First repeated:", ch)
        break
    seen.add(ch)

text = "swiss"
freq = {}
for ch in text:
    freq[ch] = freq.get(ch, 0) + 1
for ch in text:
    if freq[ch] == 1:
        print("First non-repeating:", ch)
        break

words = ["apple", "ant", "banana", "ball", "cat", "car"]
groups = {}
for word in words:
    first = word[0]
    if first in groups:
        groups[first].append(word)
    else:
        groups[first] = [word]
print("Grouped:", groups)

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
print("Words by length:", result)

text = "programming"
freq = {}
for ch in text:
    freq[ch] = freq.get(ch, 0) + 1
highest = second = 0
for count in freq.values():
    if count > highest:
        highest = count
for count in freq.values():
    if second < count < highest:
        second = count
print("Second distinct frequency:", second)
for ch, count in freq.items():
    if count == second:
        print(ch, count)

numbers = [3, 4, -1, 1]
missing = 1
while missing in numbers:
    missing += 1
print("First missing positive:", missing)

numbers = [100, 4, 200, 1, 3, 2]
longest = 0
for num in numbers:
    current, count = num, 1
    while current + 1 in numbers:
        current += 1
        count += 1
    if count > longest:
        longest = count
print("Longest consecutive length:", longest)

text = "abcabcbb"
start, longest, seen = 0, 0, {}
for i, char in enumerate(text):
    if char in seen and seen[char] >= start:
        start = seen[char] + 1
    seen[char] = i
    length = i - start + 1
    if length > longest:
        longest = length
print("Longest unique substring:", longest)

# SLIDING WINDOW
numbers, k = [2, 1, 5, 1, 3, 2], 3
current = sum(numbers[:k])
best = current
for i in range(k, len(numbers)):
    current = current - numbers[i-k] + numbers[i]
    if current > best:
        best = current
print("Maximum window sum:", best)

numbers, k = [4, 2, 1, 7, 8, 1, 2], 3
current = sum(numbers[:k])
best = current
for i in range(k, len(numbers)):
    current = current - numbers[i-k] + numbers[i]
    if current < best:
        best = current
print("Minimum window sum:", best)

numbers = [1, 3, 5, 2, 2]
total, left = sum(numbers), 0
for i in range(len(numbers)):
    right = total - left - numbers[i]
    if left == right:
        print("Equilibrium index:", i)
        break
    left += numbers[i]
else:
    print("No equilibrium index")

# SEARCHING
numbers, target = [10, 25, 30, 45, 50, 65], 45
found = False
for i in range(len(numbers)):
    if numbers[i] == target:
        print("Linear search index:", i)
        found = True
        break
if not found:
    print("Not found")

numbers, target = [5, 10, 15, 20, 25, 30, 35, 40], 25
low, high, found = 0, 7, False
while low <= high:
    mid = (low + high) // 2
    if numbers[mid] == target:
        print("Binary search index:", mid)
        found = True
        break
    elif numbers[mid] < target:
        low = mid + 1
    else:
        high = mid - 1
if not found:
    print("Not found")

# SORTING
numbers = [5, 3, 8, 4, 2]
for i in range(len(numbers)):
    for j in range(len(numbers) - 1 - i):
        if numbers[j] > numbers[j+1]:
            numbers[j], numbers[j+1] = numbers[j+1], numbers[j]
print("Bubble sort:", numbers)

numbers = [64, 25, 12, 22, 11]
for i in range(len(numbers)):
    min_index = i
    for j in range(i + 1, len(numbers)):
        if numbers[j] < numbers[min_index]:
            min_index = j
    numbers[i], numbers[min_index] = numbers[min_index], numbers[i]
print("Selection sort:", numbers)

numbers = [5, 3, 8, 4, 2]
for i in range(1, len(numbers)):
    key, j = numbers[i], i - 1
    while j >= 0 and numbers[j] > key:
        numbers[j+1] = numbers[j]
        j -= 1
    numbers[j+1] = key
print("Insertion sort:", numbers)

# ASSESSMENT – TEN QUESTION TOPICS
# Q1 second-largest distinct
numbers = [10, 45, 20, 85, 65, 85, 30]
largest = second = float("-inf")
for n in numbers:
    if n > largest:
        second, largest = largest, n
    elif n < largest and n > second:
        second = n
print("Assessment Q1:", second)

# Q2 missing number 1..8
numbers = [1, 2, 3, 5, 6, 7, 8]
for n in range(1, 9):
    if n not in numbers:
        print("Assessment Q2:", n)
        break

# Q3 character frequency
text = "generativeai"
freq = {}
for ch in text:
    freq[ch] = freq.get(ch, 0) + 1
print("Assessment Q3:", freq)

# Q4 first non-repeating
text = "swiss"
freq = {}
for ch in text:
    freq[ch] = freq.get(ch, 0) + 1
for ch in text:
    if freq[ch] == 1:
        print("Assessment Q4:", ch)
        break

# Q5 move zeros
numbers = [0, 1, 0, 3, 12, 0, 5]
result, zeros = [], 0
for n in numbers:
    if n == 0:
        zeros += 1
    else:
        result.append(n)
for _ in range(zeros):
    result.append(0)
print("Assessment Q5:", result)

# Q6 target pairs
numbers, target = [2, 4, 3, 5, 7, 8, 1], 9
for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        if numbers[i] + numbers[j] == target:
            print("Assessment Q6:", numbers[i], numbers[j])

# Q7 most frequent
numbers = [1, 2, 3, 2, 4, 2, 5, 3, 3, 3]
freq = {}
for n in numbers:
    freq[n] = freq.get(n, 0) + 1
most, count = None, 0
for n, c in freq.items():
    if c > count:
        most, count = n, c
print("Assessment Q7:", most, count)

# Q8 binary search
numbers, target = [5, 10, 15, 20, 25, 30, 35, 40], 25
low, high = 0, len(numbers) - 1
while low <= high:
    mid = (low + high) // 2
    if numbers[mid] == target:
        print("Assessment Q8:", mid)
        break
    elif numbers[mid] < target:
        low = mid + 1
    else:
        high = mid - 1

# Q9 Bubble Sort
numbers = [9, 4, 7, 1, 6, 2]
for i in range(len(numbers)):
    for j in range(len(numbers) - 1 - i):
        if numbers[j] > numbers[j+1]:
            numbers[j], numbers[j+1] = numbers[j+1], numbers[j]
print("Assessment Q9:", numbers)

# Q10 longest word
sentence = "Python is powerful for Generative AI development"
longest = ""
for word in sentence.split():
    if len(word) > len(longest):
        longest = word
print("Assessment Q10:", longest)
