# NAME – SURYANSH RAI
# ENROLLMENT – 0103CS231425 
# BATCH – 6 
# BATCH TIME – 12:10 TO 01:50 


# Q1. SOLUTION
num = int(input("Enter a number: "))
if num > 0:
    print("Positive")
elif num < 0:
    print("Negative")
else:
    print("Zero")

# Q2. SOLUTION
num = int(input("Enter a number: "))
if num % 2 == 0:
    print("Even")
else:
    print("Odd")

# Q3. SOLUTION
year = int(input("Enter year: "))
if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
    print("Leap Year")
else:
    print("Not a Leap Year")

# Q4. SOLUTION
a = int(input("Enter a number: "))
b = int(input("Enter a number: "))
if a > b:
    print("Greatest:", a)
else:
    print("Greatest:", b)

# Q5. SOLUTION
age = int(input("Enter age: "))
if age >= 18:
    print("Eligible to vote")
else:
    print("Not eligible to vote")

# Q6. SOLUTION
ch = input("Enter a character: ")
if ch in "aeiouAEIOU":
    print("Vowel")
else:
    print("Consonant")

# Q7. SOLUTION
num = int(input("Enter a number: "))
if num % 5 == 0:
    print("Divisible by 5")
else:
    print("Not divisible by 5")

# Q8. SOLUTION
num = int(input("Enter a number: "))
if -9 <= num <= 9:
    print("Single-digit number")
elif -99 <= num <= 99:
    print("Two-digit number")
else:
    print("More than two-digit number")

# Q9. SOLUTION
marks = int(input("Enter marks: "))
if marks >= 40:
    print("Pass")
else:
    print("Fail")

# Q10. SOLUTION
num = int(input("Enter a number: "))
if num % 3 == 0 and num % 7 == 0:
    print("Multiple of both 3 and 7")
else:
    print("Not a multiple of both 3 and 7")

# Ladder If & Nested If:
# Q1. SOLUTION
a = int(input("Enter value of a "))
b = int(input("Enter value of b "))
c = int(input("Enter value of c "))
if a >= b:
    if a >= c:
        print("a is greatest")
    else:
        print("c is greatest")
elif b >= c:
    print("b is greatest")
else:
    print("c is greatest")

# Q2. SOLUTION
age = int(input("Enter age: "))
if age < 13:
    print("Child")
elif age <= 19:
    print("Teenager")
elif age <= 59:
    print("Adult")
else:
    print("Senior")

# Q3. SOLUTION
marks = int(input("Enter marks: "))
if marks >= 90:
    print("A")
elif marks >= 75:
    print("B")
elif marks >= 50:
    print("C")
elif marks >= 35:
    print("D")
else:
    print("Fail")

# Q4. SOLUTION
a = int(input("Enter value of a "))
b = int(input("Enter value of b "))
c = int(input("Enter value of c "))
if a == b == c:
    print("Equilateral")
elif a == b or b == c or a == c:
    print("Isosceles")
else:
    print("Scalene")

# Q5. SOLUTION
ch = input("Enter a character: ")
if ch.isupper():
    print("Uppercase")
elif ch.islower():
    print("Lowercase")
elif ch.isdigit():
    print("Digit")
else:
    print("Special Symbol")

# Q6. SOLUTION
unit = int(input("Enter units: "))
if unit <= 100:
    bill = unit * 5
elif unit <= 200:
    bill = (100 * 5) + (unit - 100) * 7
else:
    bill = (100 * 5) + (100 * 7) + (unit - 200) * 10
print("Bill =", bill)

# Q7. SOLUTION
a = int(input("Enter value of a "))
b = int(input("Enter value of b "))
c = int(input("Enter value of c "))
d = int(input("Enter value of d "))
if a >= b:
    if a >= c:
        if a >= d:
            print("a is greatest")
        else:
            print("d is greatest")
    else:
        if c >= d:
            print("c is greatest")
        else:
            print("d is greatest")
else:
    if b >= c:
        if b >= d:
            print("b is greatest")
        else:
            print("d is greatest")
    else:
        if c >= d:
            print("c is greatest")
        else:
            print("d is greatest")

# Q8. SOLUTION
year = int(input("Enter year: "))
if year % 100 == 0 and year % 400 == 0:
    print("Leap Century Year")
else:
    print("Not Leap Century Year")

# Q9. SOLUTION
bmi = float(input("Enter BMI: "))
if bmi < 18.5:
    print("Underweight")
elif bmi < 25:
    print("Normal")
elif bmi < 30:
    print("Overweight")
else:
    print("Obese")

# Q10. SOLUTION
a = int(input("Enter value of a "))
b = int(input("Enter value of b "))
c = int(input("Enter value of c "))
if a <= b:
    if a <= c:
        print("a is smallest")
    else:
        print("c is smallest")
else:
    if b <= c:
        print("b is smallest")
    else:
        print("c is smallest")

# FOR LOOP PROBLEMS:
# Q1. SOLUTION
for num in range(100, 1000):
    s = sum(int(d) ** 3 for d in str(num))
    if s == num:
        print(num, end=" ")
print()

# Q2. SOLUTION
n = int(input("Enter n: "))
count = 0
num = 2
while count < n:
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            break
    else:
        print(num, end=" ")
        count += 1
    num += 1
print()

# Q3. SOLUTION
for num in range(1, 501):
    if num % 3 == 0 and sum(int(d) for d in str(num)) <= 10:
        print(num, end=" ")
print()

# Q4. SOLUTION
n = int(input("Enter height: "))
for i in range(1, n + 1):
    print("*" * i)

# Q5. SOLUTION
text = input("Enter a string: ")
alphabet = "abcdefghijklmnopqrstuvwxyz"
is_pangram = True
text_lower = text.lower()
for char in alphabet:
    if char not in text_lower:
        is_pangram = False
        break
if is_pangram:
    print(f"'{text}' is a pangram.")
else:
    print(f"'{text}' is not a pangram.")

# Q6. SOLUTION
print("Twin primes between 1 and 100 are:")
for i in range(2, 99):
    prime1 = True
    for j in range(2, int(i ** 0.5) + 1):
        if i % j == 0:
            prime1 = False
            break
    prime2 = True
    for k in range(2, int((i + 2) ** 0.5) + 1):
        if (i + 2) % k == 0:
            prime2 = False
            break
    if prime1 and prime2:
        print(f"({i}, {i+2})")

# Q7. SOLUTION
num = int(input("Enter a number: "))
sum_digits = 0
for digit in str(num):
    sum_digits += int(digit)
if num % sum_digits == 0:
    print(num, "is a Harshad number.")
else:
    print(num, "is not a Harshad number.")

# Q8. SOLUTION
n = int(input("Enter number of rows for Pascal's Triangle: "))
print("Pascal's Triangle:")
for i in range(n):
    print(" " * (n - i), end="")
    val = 1
    for j in range(i + 1):
        print(val, end=" ")
        val = val * (i - j) // (j + 1)
    print()

# Q9. SOLUTION
n = int(input("Enter the value of n: "))
total = 0
for i in range(1, n + 1):
    total += i * i
print("Sum of the series 1² + 2² + ... +", n, "² =", total)

# Q10. SOLUTION
num = int(input("Enter a number: "))
original_num = num
sum_factorial = 0
for digit in str(num):
    fact = 1
    for i in range(1, int(digit) + 1):
        fact *= i
    sum_factorial += fact
if sum_factorial == original_num:
    print(original_num, "is a Strong number.")
else:
    print(original_num, "is not a Strong number.")

# WHILE LOOP PROBLEMS:
# Q11. SOLUTION
num = int(input("Enter a number: "))
rev = 0
temp = num
while temp > 0:
    rev = rev * 10 + temp % 10
    temp //= 10
prime = True
if rev < 2:
    prime = False
else:
    i = 2
    while i * i <= rev:
        if rev % i == 0:
            prime = False
            break
        i += 1
print("Reversed number:", rev)
if prime:
    print(rev, "is prime")
else:
    print(rev, "is not prime")

# Q12. SOLUTION
total = 0
while total <= 100:
    num = int(input("Enter a number: "))
    total += num
print("Sum of numbers is now greater than 100:", total)

# Q13. SOLUTION
num = int(input("Enter a number: "))
temp = num
is_duck = False
while temp > 0:
    digit = temp % 10
    if digit == 0 and temp != num:
        is_duck = True
    temp //= 10
if is_duck:
    print(num, "is a Duck number")
else:
    print(num, "is not a Duck number")

# Q14. SOLUTION
num = int(input("Enter a number: "))
temp = num
while temp != 1 and temp != 4:
    sum_sq = 0
    while temp > 0:
        digit = temp % 10
        sum_sq += digit * digit
        temp //= 10
    temp = sum_sq
if temp == 1:
    print(num, "is a Happy number")
else:
    print(num, "is not a Happy number")

# Q15. SOLUTION
num = int(input("Enter a number: "))
i = 2
largest = 1
temp_num = num
while i <= temp_num:
    if temp_num % i == 0:
        largest = i
        temp_num //= i
    else:
        i += 1
print("Largest prime factor is:", largest)

# Q16. SOLUTION
while True:
    s = input("Enter a string: ")
    if s == s[::-1]:
        print("Palindrome entered!")
        break
    else:
        print("Not a palindrome, try again.")

# Q17. SOLUTION
num = int(input("Enter a number: "))
while num >= 10:
    sum_digits = 0
    temp = num
    while temp > 0:
        sum_digits += temp % 10
        temp //= 10
    num = sum_digits
print("Digital root is:", num)

# Q18. SOLUTION
n = int(input("Enter a number: "))
print("Collatz sequence:", n, end=" ")
while n != 1:
    if n % 2 == 0:
        n //= 2
    else:
        n = 3 * n + 1
    print(n, end=" ")
print()

# Q19. SOLUTION
num = int(input("Enter a number: "))
sq = num * num
d = len(str(num))
right = sq % (10 ** d)
left = sq // (10 ** d)
if left + right == num:
    print(num, "is a Kaprekar number")
else:
    print(num, "is not a Kaprekar number")

# Q20. SOLUTION
balance = 0
while True:
    print("ATM Menu:")
    print("1. Check balance")
    print("2. Deposit money")
    print("3. Withdraw money")
    print("4. Exit")
    choice = int(input("Enter your choice: "))
    if choice == 1:
        print("Balance:", balance)
    elif choice == 2:
        amt = float(input("Enter amount to deposit: "))
        balance += amt
        print("Deposited", amt)
    elif choice == 3:
        amt = float(input("Enter amount to withdraw: "))
        if amt <= balance:
            balance -= amt
            print("Withdrawn", amt)
        else:
            print("Insufficient balance")
    elif choice == 4:
        print("Exiting...")
        break
    else:
        print("Invalid choice, try again")
