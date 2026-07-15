import json

dataset = [
    {
        'instruction': 'Explain this Python error and suggest a fix.',
        'input': 'TypeError: can only concatenate str (not "int") to str\n\nCode: result = "Age: " + 25',
        'output': 'You are trying to join a string with a number. Python does not do that automatically. Convert the number to string first.\n\nFix: result = "Age: " + str(25)'
    },
    {
        'instruction': 'Explain this Python error and suggest a fix.',
        'input': 'IndexError: list index out of range\n\nCode: items = [1, 2, 3]\nprint(items[5])',
        'output': 'You are trying to access index 5 but the list only has 3 items (indices 0, 1, 2).\n\nFix: Make sure index is less than len(items). Use items[-1] for the last element.'
    },
    {
        'instruction': 'Explain this Python error and suggest a fix.',
        'input': 'KeyError: username\n\nCode: data = {"name": "Sai"}\nprint(data["username"])',
        'output': 'The key username does not exist in the dictionary. Available keys are: name.\n\nFix: Use data.get("username", "default") to avoid crash, or check with if "username" in data first.'
    },
    {
        'instruction': 'Explain this Python error and suggest a fix.',
        'input': 'AttributeError: NoneType object has no attribute split\n\nCode: result = some_function()\nwords = result.split(" ")',
        'output': 'The function returned None instead of a string. You are calling .split() on None which does not work.\n\nFix: Add a check: if result is not None: words = result.split(" ")'
    },
    {
        'instruction': 'Explain this Python error and suggest a fix.',
        'input': 'ImportError: No module named pandas\n\nCode: import pandas as pd',
        'output': 'The pandas library is not installed in your current environment.\n\nFix: Run pip install pandas in your terminal. If using a virtual environment, make sure it is activated first.'
    },
    {
        'instruction': 'Explain this Python error and suggest a fix.',
        'input': 'IndentationError: expected an indented block\n\nCode: def hello():\nprint("hi")',
        'output': 'The code inside your function needs to be indented. Python uses indentation to know what belongs inside a function.\n\nFix: Add 4 spaces before print:\ndef hello():\n    print("hi")'
    },
    {
        'instruction': 'Explain this Python error and suggest a fix.',
        'input': 'ValueError: invalid literal for int() with base 10: hello\n\nCode: number = int("hello")',
        'output': 'You are trying to convert hello to a number but it is not a valid number.\n\nFix: Make sure the string has only digits. Use try/except to handle invalid input.'
    },
    {
        'instruction': 'Explain this Python error and suggest a fix.',
        'input': 'RecursionError: maximum recursion depth exceeded\n\nCode: def factorial(n):\n    return n * factorial(n-1)',
        'output': 'Your function calls itself forever because there is no stopping condition.\n\nFix: Add a base case:\ndef factorial(n):\n    if n <= 1:\n        return 1\n    return n * factorial(n-1)'
    },
    {
        'instruction': 'Explain this Python error and suggest a fix.',
        'input': 'FileNotFoundError: No such file or directory: data.csv\n\nCode: f = open("data.csv", "r")',
        'output': 'The file data.csv does not exist in the current directory. Either filename is wrong or you are in the wrong folder.\n\nFix: Check path with os.path.exists("data.csv"). Or use the full path.'
    },
    {
        'instruction': 'Explain this Python error and suggest a fix.',
        'input': 'ZeroDivisionError: division by zero\n\nCode: average = total / count',
        'output': 'You are dividing by zero because count is 0.\n\nFix: Check before dividing:\nif count != 0:\n    average = total / count\nelse:\n    average = 0'
    },
    {
        'instruction': 'Explain this Python error and suggest a fix.',
        'input': 'TypeError: int object is not iterable\n\nCode: for i in 5:\n    print(i)',
        'output': 'You are trying to loop over a single number. For loops need something iterable like a list or range.\n\nFix: Use range(5):\nfor i in range(5):\n    print(i)'
    },
    {
        'instruction': 'Explain this Python error and suggest a fix.',
        'input': 'TypeError: missing 1 required positional argument: name\n\nCode: def greet(name):\n    print(f"Hi {name}")\n\ngreet()',
        'output': 'You called greet() without passing the name argument it needs.\n\nFix: Pass the argument: greet("Sai"). Or make it optional: def greet(name="World").'
    },
    {
        'instruction': 'Explain this Python error and suggest a fix.',
        'input': 'SyntaxError: EOL while scanning string literal\n\nCode: message = "Hello world',
        'output': 'You opened a string with a quote but never closed it.\n\nFix: Add the closing quote: message = "Hello world"'
    },
    {
        'instruction': 'Explain this Python error and suggest a fix.',
        'input': 'NameError: name x is not defined\n\nCode: print(x)',
        'output': 'You are using variable x that was never created.\n\nFix: Define x before using it:\nx = 10\nprint(x)'
    },
    {
        'instruction': 'Explain this Python error and suggest a fix.',
        'input': 'TypeError: unsupported operand type(s) for +: int and list\n\nCode: result = 5 + [1, 2, 3]',
        'output': 'You cannot add a number to a list directly.\n\nFix: To add 5 to each item: [5 + i for i in [1, 2, 3]]\nTo prepend: [5] + [1, 2, 3]'
    },
    {
        'instruction': 'Explain this Python error and suggest a fix.',
        'input': 'UnboundLocalError: local variable count referenced before assignment\n\nCode: count = 0\ndef increment():\n    count += 1',
        'output': 'Inside the function, Python thinks count is local because you assign to it. But it has not been created locally.\n\nFix: Add global count at start of function, or pass count as parameter.'
    },
    {
        'instruction': 'Explain this Python error and suggest a fix.',
        'input': 'StopIteration\n\nCode: my_iter = iter([1, 2])\nnext(my_iter)\nnext(my_iter)\nnext(my_iter)',
        'output': 'You called next() more times than there are items. Iterator is empty.\n\nFix: Use for loop, or wrap in try/except StopIteration.'
    },
    {
        'instruction': 'Explain this Python error and suggest a fix.',
        'input': 'json.decoder.JSONDecodeError: Expecting value: line 1 column 1\n\nCode: import json\ndata = json.loads("")',
        'output': 'You are parsing an empty string as JSON. Nothing to decode.\n\nFix: Check if string is not empty before parsing:\nif raw_text:\n    data = json.loads(raw_text)'
    },
    {
        'instruction': 'Explain this Python error and suggest a fix.',
        'input': 'PermissionError: Permission denied: /etc/config\n\nCode: f = open("/etc/config", "w")',
        'output': 'You do not have write permission to that system path.\n\nFix: Write to your own folder instead like ./config or your home directory.'
    },
    {
        'instruction': 'Explain this Python error and suggest a fix.',
        'input': 'ModuleNotFoundError: No module named cv2\n\nCode: import cv2',
        'output': 'OpenCV is not installed. Package name is different from import.\n\nFix: Run pip install opencv-python (not pip install cv2).'
    },
    {
        'instruction': 'Explain this Python error and suggest a fix.',
        'input': 'TypeError: object of type NoneType has no len()\n\nCode: result = some_function()\nprint(len(result))',
        'output': 'some_function() returned None. None has no length.\n\nFix: Check first:\nif result is not None:\n    print(len(result))'
    },
    {
        'instruction': 'Explain this Python error and suggest a fix.',
        'input': 'ConnectionRefusedError: Connection refused\n\nCode: requests.get("http://localhost:5000/api")',
        'output': 'Nothing is running on localhost:5000. Server is not started.\n\nFix: Start your server first. Check port number is correct.'
    },
    {
        'instruction': 'Explain this Python error and suggest a fix.',
        'input': 'UnicodeDecodeError: utf-8 codec cannot decode byte 0xff\n\nCode: with open("file.bin", "r") as f:\n    data = f.read()',
        'output': 'You are reading a binary file as text. Bytes are not valid UTF-8.\n\nFix: Open in binary mode: open("file.bin", "rb").'
    },
    {
        'instruction': 'Explain this Python error and suggest a fix.',
        'input': 'OverflowError: math range error\n\nCode: import math\nresult = math.exp(1000)',
        'output': 'Result is too large for float type.\n\nFix: Use decimal module or check input is reasonable before computing.'
    },
    {
        'instruction': 'Explain this Python error and suggest a fix.',
        'input': 'RuntimeError: dictionary changed size during iteration\n\nCode: for key in d:\n    if key == "a":\n        del d[key]',
        'output': 'You are deleting from dict while looping over it. Not allowed.\n\nFix: Collect keys first:\nto_delete = [k for k in d if k == "a"]\nfor k in to_delete:\n    del d[k]'
    },
]

with open('error_explanations.jsonl', 'w') as f:
    for item in dataset:
        f.write(json.dumps(item) + '\n')

print(f'Dataset created: {len(dataset)} examples')