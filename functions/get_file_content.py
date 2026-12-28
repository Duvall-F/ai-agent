import os
from config import MAX_CHARS

def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        # Get an absolute path from a relative path
        # Example, "calculator" = "/home/tray2/workspace/duvall-f/bootdotdev-projects/ai-agent/calculator"
        working_dir_abs = os.path.abspath(working_directory)

        # Joins two paths together safely (handles slashes) then normalizes a path (handles stuff like ...)
        target_file_path = os.path.normpath(os.path.join(working_dir_abs, file_path))

        # finds the longest sub-path shared by tow paths
        valid_target_dir = os.path.commonpath([working_dir_abs, target_file_path]) == working_dir_abs # Outcome will be True or False

        if valid_target_dir is False:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if os.path.isfile(target_file_path) is False: # Checks if a path points to an existing regular file 
            return f'Error: File not found or is not a regular file: "{file_path}"'

        with open(target_file_path, "r") as f: # opens a file for reading or writing
            file_content_string = f.read(MAX_CHARS) # reads a text file to a string, can specify max num of characters
            if f.read(1):
                file_content_string += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
        
        return file_content_string
    
    except Exception as e:
        return f'Error: reading file "{file_path}": {e}'

schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "Get the contents of a file, return its content as a string",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "File path used to read the contents, relative to the working directory.",
                },
            },
            "required": ["file_path"],
        },
    },
}