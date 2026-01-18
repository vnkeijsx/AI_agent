import os
from google.genai import types

def get_files_info(working_directory, directory="."):
    try:   
        abs_path =  os.path.abspath(working_directory)
        full_path = os.path.normpath(os.path.join(abs_path, directory))
        valid_target_dir = os.path.commonpath([abs_path, full_path])

        if abs_path != valid_target_dir:
            return(f"Results for '{directory}' directory:\n     Error: Cannot list '{directory}' as it is outside the permitted working directory")
        
        if not os.path.isdir(full_path):
            return(f"Results for '{directory}' directory:\n     Error:'{directory}' is not a directory")
        
        lines = []

        if directory == ".":
            lines.append(f"Results for current directory:")
        else:
            lines.append(f"Results for '{directory}' directory")

        for file in os.listdir(full_path):
            dir_path = os.path.join(full_path, file)
            lines.append(f"    - {file}: file_size={os.path.getsize(dir_path)}, is_dir={os.path.isdir(dir_path)}")
        return "/n".join(lines)

    except Exception as err:
        return (f"Error: {err}")
    


schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)
