import os

script_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(script_dir, input("Filename: "))

with open(file_path, "r") as file:
    prog = file.readlines()

stack = []

box = 0
index = 0

while index != len(prog):
    line = prog[index]
    if line.isdigit():
        stack.append(int(line))
    elif line[0] == "\"" and line[-1] == "\"":
        string = line[1:-1]
        for char in string:
            stack.append(char)
    elif line == "V":
        while True:
            char = input()
            if len(char) == 1:
                break
        stack.append(char)
    elif line == "v":
        stack.append(int(input()))
    elif line == "VV":
        print(stack.pop(), end = " ")
    elif line == "Vv":
        print(chr(stack.pop()), end = "")
    elif line == "vV":
        box = stack.pop()
    elif line == "vv":
        stack.append(box)
        box = 0
    elif line == "vVV":
        index = stack.pop()
    elif line == "vVVv":
        a = stack.pop()
        b = stack.pop()
        stack.append(a + b)
    elif line == "VvvV":
        a = stack.pop()
        b = stack.pop()
        stack.append(b - a)
    elif line == "vVvV":
        a = stack.pop()
        b = stack.pop()
        stack.append(a * b)
    elif line == "VvVv":
        a = stack.pop()
        b = stack.pop()
        stack.append(b // a)
    elif line == "vVVV":
        a = stack.pop()
        b = stack.pop()
        stack.append(b % a)
    elif line == "VVVv":
        a = stack.pop()
        b = stack.pop()
        stack.append(b ** a)
    elif line == "Vvvv":
        stack.pop()
    elif line == "vvvV":
        a = stack.pop()
        b = stack.pop()
        stack.append(a)
        stack.append(b)
    elif line == "vvvv":
        a = stack.pop()
        stack.append(a)
    index += 1
