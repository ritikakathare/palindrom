import sys

if len(sys.argv) == 2:
    script_name = sys.argv[0]
    text = sys.argv[1]
else:
    script_name = sys.argv[0]
    text = "level"

string = text.lower()

if string == string[::-1]:
    result = "Palindrome"
else:
    result = "Not Palindrome"

print("Input String:", text)
print("Result:", result)
