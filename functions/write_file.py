import os
from google.genai import types

def write_file(working_directory, file_path, content):
    try:
        abs_path =  os.path.abspath(working_directory)
        full_path = os.path.normpath(os.path.join(abs_path, file_path))
        valid_target_dir = os.path.commonpath([abs_path, full_path])

        if abs_path != valid_target_dir:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        
        if os.path.isdir(full_path):
            return f'Error: Cannot write to "{file_path}" as it is a directory'

        parent_dir = os.path.dirname(full_path)

        if parent_dir:
            os.makedirs(parent_dir, exist_ok=True)

        with open(full_path, "w") as file:
            file.write(content)

        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    
    except Exception as err:
        return f"Error: {err}"
    
schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="writes and overwrites file(s)",
    parameters=types.Schema(
        required=["file_path"],
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path of the file relative to the working directory",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Optional list of command line arguments to pass to the python script",
            )
        },
    ),
) 