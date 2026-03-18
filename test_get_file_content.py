from functions.get_file_content import get_file_content
from config import MAX_CHARS

def run_debug_tests():
    # 1. Test Truncation with lorem.txt
    print("Testing get_file_content('calculator', 'lorem.txt'):")
    content = get_file_content("calculator", "lorem.txt")
    print(f"  Content length: {len(content)}")
    if f"truncated at {MAX_CHARS} characters" in content:
        print("  ✅ Truncation message found at end of content.")
    else:
        print("  ❌ Truncation message NOT found.")
    print()

    # 2. Test valid files
    print("get_file_content('calculator', 'main.py'):")
    print(get_file_content("calculator", "main.py"))
    print("-" * 20)

    print("get_file_content('calculator', 'pkg/calculator.py'):")
    print(get_file_content("calculator", "pkg/calculator.py"))
    print("-" * 20)

    # 3. Test Security (Outside working directory)
    print("get_file_content('calculator', '/bin/cat'):")
    result = get_file_content("calculator", "/bin/cat")
    print(f"    {result}")
    print()

    # 4. Test missing file
    print("get_file_content('calculator', 'pkg/does_not_exist.py'):")
    result = get_file_content("calculator", "pkg/does_not_exist.py")
    print(f"    {result}")

if __name__ == "__main__":
    run_debug_tests()