from functions.get_files_info import get_files_info

def print_result(arg1,arg2):
    print(f"Result for {'current' if arg2 == "." else '\''+arg2+'\''} directory:")
    print(get_files_info(arg1,arg2))

print_result("calculator", ".")
print_result("calculator", "pkg")
print_result("calculator", "/bin")
print_result("calculator", "../")
