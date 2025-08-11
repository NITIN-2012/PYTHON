def check(s):
    return s == s[::-1]

a = input("Enter a string: ")
if check(a):
    print(a,' is a palindrome.')
else:
    print(a,' is not a palindrome.')