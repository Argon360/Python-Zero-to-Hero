# Module 2: Control Flow

## Objectives
- Use `if`, `elif`, and `else` for decision making.
- Use `for` loops to iterate over sequences.
- Use `while` loops for conditional iteration.
- Understand `break` and `continue`.

## Content
### 1. Conditionals
```python
score = 85
if score >= 90:
    print("A")
elif score >= 80:
    print("B")
else:
    print("C")
```

### 2. Loops
```python
# For loop
for i in range(5):
    print(i)

# While loop
count = 0
while count < 5:
    print(count)
    count += 1
```

## Exercise
Write a program that prints numbers from 1 to 20. But for multiples of 3, print "Fizz" instead of the number, and for multiples of 5, print "Buzz". For numbers which are multiples of both 3 and 5, print "FizzBuzz".

[Go to Exercise](./exercises/fizzbuzz.py)
