a = input("Enter a string: ")
l = len(a)

i = 0
while i < l // 2:
    if a[i] != a[l - 1 - i]:
        print("It is not palindrome string")
        break
    i += 1

if i == l // 2:
    print("It is Palindrome string")
