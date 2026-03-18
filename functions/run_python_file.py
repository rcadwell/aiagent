import os
import subprocess

def run_python_file(working_directory, file_path, args=None):
    try:
        # Resolve the working directory to an absolute path
        abs_working_dir = os.path.abspath(working_directory)
        
        # Resolve the file path relative to the working directory
        # This ensures the security check passes for files inside the folder
        joined_path = os.path.join(abs_working_dir, file_path)
        abs_file_path = os.path.abspath(joined_path)

        # 1. Path Validation
        if not abs_file_path.startswith(abs_working_dir):
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        
        # 2. Check if it's a regular file
        if not os.path.isfile(abs_file_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        
        # 3. Check for .py extension
        if not abs_file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        # 4. Build the command list
        command = ["python3", abs_file_path]
        if args:
            command.extend(args)

        # 5. Run the process
        result = subprocess.run(
            command,
            cwd=abs_working_dir,
            capture_output=True,
            text=True,
            timeout=30
        )

        # 6. Build the output string
        output_parts = []
        
        if result.returncode != 0:
            output_parts.append(f"Process exited with code {result.returncode}")
        
        if result.stdout:
            output_parts.append(f"STDOUT: {result.stdout.strip()}")
        
        if result.stderr:
            output_parts.append(f"STDERR: {result.stderr.strip()}")

        if not result.stdout and not result.stderr:
            output_parts.append("No output produced")

        return "\n".join(output_parts)

    except Exception as e:
        return f"Error: executing Python file: {e}"