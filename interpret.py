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
        index += 1
    elif line[0] == "\"" and line[-1] == "\"":
        string = line[1:-1]
        for char in string:
            stack.append(char)
        index += 1
    elif line == "V":
        while True:
            char = input("Please input a character: ")
            if len(char) == 1:
                break
        index += 1
        stack.append(char)
    elif line == "v":
        stack.append(int(input("Please input an integer: ")))
        index += 1
    elif line == "VV":
        print(stack.pop(), end = " ")
        index += 1
    elif line == "Vv":
        print(chr(stack.pop()), end = "")
        index += 1
    elif line == "vV":
        box = stack.pop()
        index += 1
    elif line == "vv":
        stack.append(box)
        box = 0
        index += 1
    elif line == "vVV":
        index = stack.pop()
        stack.append(index)
    elif line == "vVVv":
        a = stack.pop()
        b = stack.pop()
        stack.append(a + b)
        index += 1
    elif line == "VvvV":
        a = stack.pop()
        b = stack.pop()
        stack.append(b - a)
        index += 1
    elif line == "vVvV":
        a = stack.pop()
        b = stack.pop()
        stack.append(a * b)
        index += 1
    elif line == "VvVv":
        a = stack.pop()
        b = stack.pop()
        stack.append(b // a)
        index += 1
    elif line == "vVVV":
        a = stack.pop()
        b = stack.pop()
        stack.append(b % a)
        index += 1
    elif line == "VVVv":
        a = stack.pop()
        b = stack.pop()
        stack.append(b ** a)
        index += 1
    elif line == "Vvvv":
        stack.pop()
        index += 1
    elif line == "vvvV":
        a = stack.pop()
        b = stack.pop()
        stack.append(a)
        stack.append(b)
        index += 1
    elif line == "vvvv":
        a = stack.pop()
        stack.append(a)
        index += 1
    elif line == "VVVV":
        stack = stack[::-1]
