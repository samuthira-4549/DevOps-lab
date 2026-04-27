def addBinary(a, b):
    i, j = len(a)-1, len(b)-1
    carry = 0
    result = ""

    while i >= 0 or j >= 0 or carry:
        s = carry

        if i >= 0:
            s += int(a[i])
            i -= 1

        if j >= 0:
            s += int(b[j])
            j -= 1

        result = str(s % 2) + result
        carry = s // 2

    return result

a = input("Enter first binary number: ")
b = input("Enter second binary number: ")

print("Sum:", addBinary(a, b))
