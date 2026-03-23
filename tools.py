# tools.py
from google.genai import types

# 1. Schema for listing files
schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from",
            ),
        },
    ),
)

# 2. Schema for reading file content
schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads and returns the full text content of a specified file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The relative path to the file to be read",
            ),
        },
        required=["file_path"],
    ),
)

# 3. Execute Python files with optional arguments
schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="EXECUTE a Python script and return its output. Use this whenever you are asked to 'run' or 'execute' a file.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the Python file to execute",
            ),
            "arguments": types.Schema(
                type=types.Type.STRING,
                description="Optional command line arguments to pass to the script",
            ),
        },
        required=["file_path"],
    ),
)

# 4. Write or overwrite files
schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes or overwrites content to a specified file",
    parameters=types.Schema(
      type=types.Type.OBJECT,
      properties={
        "file_path": types.Schema(
          type=types.Type.STRING,
          description="The relative path where the file should be written",
        ),
        "content": types.Schema(
            type=types.Type.STRING,
            description="The text content to be saved in the file",
        ),
      },
      required=["file_path", "content"],
    ),
)

# Group them into a "Toolbox" for easy importing
available_functions = [
    types.Tool(
        function_declarations=[
            schema_get_files_info,
            schema_get_file_content,
            schema_run_python_file,
            schema_write_file,
        ]
    )
]