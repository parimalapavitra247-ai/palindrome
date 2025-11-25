import sys

def palindrome(s):
    rev = ""
    for ch in s:
        rev = ch + rev
    if s == rev:
        return "Palindrome"
    else:
        return "Not palindrome"


if __name__ == "__main__":
    print("=== Palindrome ===")
    try:
        if len(sys.argv) == 2:
            # Case 1: Argument passed
            s = sys.argv[1]
        else:
            # Case 2: Console input
            s = input("Enter value: ")

        print("=== Program parameters ===")
        print("Input value :", s)

        # Print the result
        print(palindrome(s))

    except ValueError:
        print("Invalid input! Please enter valid values.")