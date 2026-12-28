import os
import subprocess

def run_python_file(working_directory: str, file_path: str, args: list[str] | None = None) -> str:
    try:
        # Get an absolute path from a relative path
        working_dir_abs = os.path.abspath(working_directory)

        # Joins two paths together safely (handles slashes) then normalizes a path (handles stuff like ...)
        target_file_path = os.path.normpath(os.path.join(working_dir_abs, file_path))

        # finds the longest sub-path shared by tow paths
        valid_target_dir = os.path.commonpath([working_dir_abs, target_file_path]) == working_dir_abs # Outcome will be True or False

        if valid_target_dir is False:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if os.path.isfile(target_file_path) is False: # Checks if a path points to an existing regular file 
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if file_path.split(".")[-1] != "py":
            return f'Error: "{file_path}" is not a Python file'
        
        command = ["python", target_file_path]
        if args:
            command.extend(args)
        result = subprocess.run(command, cwd=working_dir_abs, capture_output=True, text=True, timeout=30)
        output: list[str] = []

        if result.returncode != 0:
            output.append(f"Process exited with code {result.returncode}")
        if not result.stdout and not result.stderr:
            output.append("No output produced")
        if result.stdout:
            output.append(f"STDOUT:\n{result.stdout}")
        if result.stderr:
            output.append(f"STDERR:\n{result.stderr}")
        return "\n".join(output)
    
    except Exception as e:
        return f"Error: executing Python file: {e}"

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Run arbitary Python code placed within within the working directory",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "File path used to locate the Python code to run, relative to the working directory.",
                },
                "args": {
                    "type": "array['string']",
                    "description": "A list of arguments that might be needed to run certain Python code/files but not all code/files"
                },
            },
            "required": ["file_path"],
        },
    },
}