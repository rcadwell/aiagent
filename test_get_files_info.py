from functions.get_files_info import get_files_info

def run_debug_tests():
    # 1. Test current directory
    print('get_files_info("calculator", "."):')
    print("Result for current directory:")
    print(get_files_info("calculator", "."))
    print() # Adding a newline for readability

    # 2. Test 'pkg' subdirectory
    print('get_files_info("calculator", "pkg"):')
    print("Result for 'pkg' directory:")
    print(get_files_info("calculator", "pkg"))
    print()

    # 3. Test absolute path outside working directory
    print('get_files_info("calculator", "/bin"):')
    print("Result for '/bin' directory:")
    # Indent the error message to match your formatting
    print(f"    {get_files_info('calculator', '/bin')}")
    print()

    # 4. Test traversal outside working directory
    print('get_files_info("calculator", "../"):')
    print("Result for '../' directory:")
    print(f"    {get_files_info('calculator', '../')}")

if __name__ == "__main__":
    run_debug_tests()