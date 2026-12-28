import os

def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        # Get an absolute path from a relative path
        # Example, "calculator" = "/home/tray2/workspace/duvall-f/bootdotdev-projects/ai-agent/calculator"
        working_dir_abs = os.path.abspath(working_directory)

        # Joins two paths together safely (handles slashes) then normalizes a path (handles stuff like ...)
        target_file_path = os.path.normpath(os.path.join(working_dir_abs, file_path))

        # finds the longest sub-path shared by tow paths
        valid_target_dir = os.path.commonpath([working_dir_abs, target_file_path]) == working_dir_abs # Outcome will be True or False

        if valid_target_dir is False:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        if os.path.isdir(target_file_path): # Checks if a path points to an existing directory 
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        
        # Creates the parent directories of the target file path 
        os.makedirs(os.path.dirname(target_file_path), exist_ok=True)

        with open(target_file_path, "w") as f:
            f.write(content)
        
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
        

    except Exception as e:
        return f"Error: writing to file: {e}"

schema_write_file = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "Write and overwrite files, within strict limits",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "File path used to write the contents to the specified file path, relative to the working directory.",
                },
                "content": {
                    "type": "string",
                    "description": "Content required to write or overwrite to a file path"
                },
            },
            "required": ["file_path", "content"],
        },
    },
}