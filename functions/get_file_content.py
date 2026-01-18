import os
from google.genai import types
from config import CHAR_LIMIT

def get_file_content(working_directory, file_path):
    try:
        abs_path =  os.path.abspath(working_directory)
        full_path = os.path.normpath(os.path.join(abs_path, file_path))
        valid_target_dir = os.path.commonpath([abs_path, full_path])        

        if abs_path != valid_target_dir:
            return (f'Error: Cannot read "{file_path}" as it is outside the permitted working directory')

        if not os.path.isfile(full_path):
            return (f'Error: File not found or is not a regular file: "{file_path}"')
        
        content = ""
        with open(full_path, "r") as file:
            content = file.read(CHAR_LIMIT)
            if file.read(1):
                content += f'[...File "{file_path}" truncated at {CHAR_LIMIT} characters]'
                
        return content
    except Exception as error:
        return (f"Error: {error}")
    
schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Get's the content of the file",
    parameters=types.Schema(
        required=["file_path"],
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path of the file relative to the working directory",
            ),
        },
    ),
)                  

    