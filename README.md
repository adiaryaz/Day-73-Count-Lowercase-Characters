# Day-73-Count-Lowercase-Characters

Day 73/100 - Python Program to Count Number of Lowercase Characters in a String

# Count Lowercase Characters

A program to dynamically calculate the total number of lowercase alphabetical characters in a user-provided string using Python's built-in string methods.

## 📝 Description

This program analyzes a string of text inputted by the user and extracts a specific metric: the total number of lowercase letters it contains.

The logic is housed entirely within the `count_lowercase_characters(input_string)` function. It begins by initializing a `count` variable at `0`. It then utilizes a `for char in input_string:` loop to sequentially iterate through every individual character within the inputted string sequence. During each iteration, the script applies Python's built-in `.islower()` string method to evaluate the character. If `.islower()` returns `True`—meaning the character is an alphabetical letter between 'a' and 'z'—the `count` variable is incremented by `1` (`count += 1`). Finally, the function returns the accumulated integer total, which the driver code captures and neatly prints to the console.

---

## 🎯 Problem Statement

### Input:

* **Input 1:** A string of text provided by the user via the terminal prompt.



### Output:

* A formatted string stating: "The number of lowercase characters in the string is: [lowercase_count]".



### Rules:

1. The program must accept a string input from the user using `input()`.


2. The core logic must be encapsulated in a function named `count_lowercase_characters(input_string)`.


3. The function must initialize a counter variable starting at `0`.


4. The function must iterate through the string using a `for` loop.


5. The function must use the `char.islower()` method to check if each character is lowercase, incrementing the counter if it is.


6. The function must return the final count, and the driver code must print it.



---

## 💡 Examples

### Example 1 (Standard Sentence)

**Input:**

```text
Hello World

```

**Output:**

```text
The number of lowercase characters in the string is: 8

```

**Explanation:** The loop iterates over every character. The `.islower()` method successfully identifies 'e', 'l', 'l', 'o', 'o', 'r', 'l', and 'd' as lowercase letters, totaling 8. The uppercase 'H' and 'W', as well as the space character, are ignored.

### Example 2 (All Uppercase)

**Input:**

```text
PYTHON 100

```

**Output:**

```text
The number of lowercase characters in the string is: 0

```

**Explanation:** There are absolutely no lowercase letters in the provided string. The uppercase letters, numbers, and spaces all evaluate to `False` when checked with `.islower()`, leaving the counter at exactly 0.

### Example 3 (Mixed Characters)

**Input:**

```text
user_name@email.com!

```

**Output:**

```text
The number of lowercase characters in the string is: 15

```

**Explanation:** The `.islower()` method strictly evaluates alphabetical characters. It counts the letters in "user", "name", "email", and "com" (15 letters total), safely bypassing the underscore, at-symbol, period, and exclamation mark.

---

## 🚀 How to Use

1. **Clone this repository** (or save the script as "Day 73.py").

```bash
git clone https://github.com/adiaryaz/Day-73-Count-Lowercase-Characters.git
cd count-lowercase-characters

```

2. **Run the program**:

```bash
python "Day 73.py"

```

Enter any word, sentence, or random string of characters when prompted to instantly discover exactly how many lowercase letters it contains!
