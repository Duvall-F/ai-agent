import os

schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}

def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        # Get an absolute path from a relative path
        # Example, "calculator" = "/home/tray2/workspace/duvall-f/bootdotdev-projects/ai-agent/calculator"
        working_dir_abs = os.path.abspath(working_directory)

        # Joins two paths together safely (handles slashes) then normalizes a path (handles stuff like ...)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))

        # finds the longest sub-path shared by two paths
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs # Outcome will be True or False

        if valid_target_dir is False:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if os.path.isdir(target_dir) is False: # Checks if a path points to an existing directory
            return f'Error: "{directory}" is not a directory'
        
        current_dir_contents = os.listdir(target_dir) # List the contents of a directory
        files_info: list[str] = []

        for item_name in current_dir_contents:
            current_item_path = os.path.join(target_dir, item_name) # Joins one of the items/files within the directory onto the target dir
            item_size = os.path.getsize(current_item_path) # Get the size of a file (in bytes)
            item_dir = os.path.isdir(current_item_path) # Checks if a path points to an existing directory (True/False)
            files_info.append(f"- {item_name}: file_size={item_size} bytes, is_dir={item_dir}")
        
        return ("\n".join(files_info))

    except Exception as e:
        return f"Error: listing files: {e}"