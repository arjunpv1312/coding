# a=int(input())
# b=int(input())
# if a>b:
#     print(a," is greater")
# elif b>a:
#     print(b," is greater")
# else:
#     print("both are equal")

# a=int(input())
# if a%4==0 or a%400==0:
#     if a%100==0:
#         print("not a leapyear")
#     else:
#         print("leapyear")

# n=int(input())
# for i in range(n,0,-1):
#     print(" "*(n-i)+"*"*i)

# n=int(input())
# for i in range(1,n+1):
#    for j in range(n-1,i-1,-1):
#        print(" ",end="")
#    for k in range(1,i+1):
#        print("*",end="")
#    print()

# n=int(input())
# for i in range(1,n+1):
#     print(" "*(n-i) + "*"*i)

# n=int(input())
# for i in range(n,0,-1):
#     print(" "*(n-i) + "*"*i)

# n=int(input())
# for i in range(n+1):
#     print("*"*i)

# a=[7,2,6,1,3]
# for i in range(1,len(a)):
#     for j in range(len(a)-1,i-1,-1):
#         if a[j]<a[j-1]:
#             a[j],a[j-1]=a[j-1],a[j]
# print(a)

# # [2,7,6,1,3]
# # [1,2,6,7,3]
# # [1,2,3,6,7]

# n=int(input())
# for i in range(1,n+1):
#     for j in range

# n=int(input())
# for i in range(1,n+1):
#     print("*"*i)

# n=int(input())
# for i in range(1,n+1):
#     print(" "*(n-i)+"*"*i)

# n=int(input())
# while n>0:
#     if n%2==0:
#         print("Even")
#     else:
#         print("Odd")
#     n=int(input())

# n=int(input())
# d=n
# p=0
# while n>0:
#     rem=n%10
#     p=p*10+rem
#     n=n//10
# print(p==d)

# n=int(input())
# for i in range(1,n+1):
#     print(" "*(n-i)+"*"*i)

#To create a diamond shape with a gap in the middle, you can modify your code to print spaces in the middle of the stars. Here's an example of how you can achieve that:
# python

# n = int(input("Enter the number of rows: "))
# for i in range(1, n + 1):
#     print(" " * (n - i) + "*" + " " * (2 * (i - 1)) + ("*" if i > 1 else ""))
# for i in range(n - 1, 0, -1):
#     print(" " * (n - i) + "*" + " " * (2 * (i - 1)) + ("*" if i > 1 else ""))

# This code will create a diamond shape with a gap in the middle. The first loop creates the top half of the diamond, and the second loop creates the bottom half. The spaces in the middle are calculated based on the current row number.            

# n=int(input())
# for i in range(1,n+1):
#     for j in range(n-i):
#         print(" ",end="")
#     for j in range(2*i-1):
#         print("*",end="")
#     print()

# n=int(input("Enter a number: "))
# for i in range(1,n+1):
#     for j in range(n-i):
#         print(" ",end=" ")
#     for j in range(2*i-1):
#         print("*",end=" ")
#     print()

#diamond shape 

# n=int(input("Enter a number: "))
# for i in range(1,n+1):
#     print(" "*(n-i)+"*"*(2*i-1))
# for i in range(n-1,0,-1):
#     print(" "*(n-i)+"*"*(2*i-1))

# 2576891
# total of even and odd 
# sum of all 
# find the position of 6 

# n=int(input("Enter a number: "))
# find=int(input("Enter a number to find: "))
# even_sum = 0
# odd_sum = 0
# sum_all = 0
# for i in str(n):
#     sum_all += int(i)
#     if int(i) % 2 == 0:
#         even_sum += int(i)
#     else:
#         odd_sum += int(i)
# # position=str(n).find(str(find)) + 1
# position = -1
# for i in range(len(str(n))):
#     if str(n)[i] == str(find):
#         position = i + 1
#         break
# print(f"Sum : {sum_all}")
# print(F"Sum of Even: {even_sum},  Sum of Odd: {odd_sum}")
# if position != -1:
#     print(f"The position of the given number is {position}")
# else:
#     print(f"{find} is not found in {n}")

#here we use number so we going to do with the string and find the position of the given number in the string
# tasks :
# 1.print letter in the string line by line
# 2.find the position of the given letter in the string
# 3.revese the string and print it line by line

# here we use the loop for this
# string = input("Enter a string: ")
# find = input("Enter a letter to find: ")
# position = -1
# for i in range(len(string)):
#     if string[i]==find:
#         position = i+1
#         break
# if position != -1:
#     print(f"The position of the given letter is {position}")
# else:
#     print(f"{find} is not found in {string}")
# for i in string:
#     print(i)
# print("Reversed string:")
# for i in range(len(string)-1,-1,-1):
#     print(string[i])

# s=input("Enter a string: ")
# for i in s:
#     print(i)

# for i in range(0,len(s)+1):
#     print(s[:i])

# now i need to reverse the string and print the pattern of the string in reverse order
# for i in range(len(s)-1,-1,-1):
#     new+=s[i]
# for i in range(0,len(s)+1 ):
#     print(new[:i])

# ASCII value for the A=65 and Z=90 and a=97 and z=122

# Common String Methods in Python

# Case Conversion
# str.upper() – Converts all characters to uppercase.
# str.lower() – Converts all characters to lowercase.
# str.capitalize() – Capitalizes the first character of the string.
# str.title() – Capitalizes the first character of each word.
# str.casefold() – Converts to lowercase for caseless matching 

# Trimming and Padding
# str.strip() – Removes leading and trailing whitespace or specified characters.
# str.lstrip() / str.rstrip() – Removes whitespace or characters from the left or right.
# str.center(width, fillchar) – Centers the string with optional fill character.
# str.ljust(width, fillchar) / str.rjust(width, fillchar) – Left or right aligns the string 

# Searching and Counting
# str.find(sub) / str.rfind(sub) – Returns the index of the first/last occurrence of a substring, or -1 if not found.
# str.index(sub) / str.rindex(sub) – Similar to find but raises ValueError if not found.
# str.count(sub) – Counts the number of non-overlapping occurrences of a substring.
# str.startswith(prefix) / str.endswith(suffix) – Checks if the string starts or ends with a specified substring 

# Replacing and Splitting
# str.replace(old, new) – Replaces occurrences of a substring with another.
# str.split(sep) – Splits the string into a list using the specified separator.
# str.rsplit(sep) – Splits from the right.
# str.join(iterable) – Joins elements of an iterable into a single string using the string as a delimiter 

# Character Checks
# str.isalpha() – Returns True if all characters are alphabetic.
# str.isdigit() – Returns True if all characters are digits.
# str.isalnum() – Returns True if all characters are alphanumeric.
# str.isspace() – Returns True if all characters are whitespace.
# str.isupper() / str.islower() – Checks if all characters are uppercase or lowercase 

# Formatting
# str.format() – Performs variable substitution and formatting.
# str.maketrans() / str.translate() – Creates translation tables and applies character replacements 

# s="python programming"
# print(s.count("p"))

# We need to work with the list with the operations like sum, max, min, average,sorting, finding the postion, add and removing an element from the list in start,end and in between the list.
# list=[2,42,53,2,42,53,79,65,86,56,97,5,8,5,86,435]
# s=0
# top=list[0]
# min=list[0]
# for i in list:
#     s+=i
#     if top< i:
#         top=i
#     if min>i:
#         min=i
# print(s)
# print(top)
# print(min)
# avg=s/(len(list))
# print(avg)
# print(list)


# n=int(input())
# if n%400==0:
#     print("yes")
# elif n%100==0:
#     print("no")
# elif n%4==0:
#     print("yes")
# else:
#     print("no")


# a=int(input())
# b=int(input())
# if a>b:
#     print("a is greatest")
# elif b>a:
#     print("b is greatest")
# else: 
#     print("both are equal")


