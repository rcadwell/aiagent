from file_manager import run_python_file

# 1. Test basic execution (usage instructions)
print("--- Test 1: Usage ---")
print(run_python_file("calculator", "main.py"))

# 2. Test execution with arguments
print("\n--- Test 2: Addition ---")
print(run_python_file("calculator", "main.py", ["3 + 5"]))

# 3. Test running the calculator's internal tests
print("\n--- Test 3: Internal Tests ---")
print(run_python_file("calculator", "tests.py"))

# 4. Test security (outside directory)
print("\n--- Test 4: Security Check ---")
print(run_python_file("calculator", "../main.py"))

# 5. Test nonexistent file
print("\n--- Test 5: Missing File ---")
print(run_python_file("calculator", "nonexistent.py"))

# 6. Test invalid file type
print("\n--- Test 6: Invalid Extension ---")
print(run_python_file("calculator", "lorem.txt"))