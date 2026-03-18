from file_manager import write_file

# Test Case 1: Simple file write
print(write_file("calculator", "calculator/lorem.txt", "wait, this isn't lorem ipsum"))

# Test Case 2: Writing into a sub-directory (pkg)
print(write_file("calculator", "calculator/pkg/morelorem.txt", "lorem ipsum dolor sit amet"))

# Test Case 3: Attempting to write outside the permitted directory
print(write_file("calculator", "/tmp/temp.txt", "this should not be allowed"))