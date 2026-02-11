from functions.get_file_content import get_file_content



gfc=get_file_content("calculator","lorem.txt")
if len(gfc) > 10100:
    raise Exception("too long output")
print(get_file_content("calculator", "main.py"))
print(get_file_content("calculator", "pkg/calculator.py"))
print(get_file_content("calculator", "/bin/cat"))
print(get_file_content("calculator", "pkg/does_not_exist.py"))
