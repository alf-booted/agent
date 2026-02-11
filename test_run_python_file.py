from functions.run_python_file import run_python_file

def f(x,y,z=None):
    if z:
        print(run_python_file(x,y,z))
    else:
        print(run_python_file(x,y))
f("calculator", "main.py")
f("calculator", "main.py", ["3 + 5"])
f("calculator", "tests.py")
f("calculator", "../main.py")
f("calculator", "nonexistent.py")
f("calculator", "lorem.txt")
