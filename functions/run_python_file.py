import os
import subprocess
from google.genai import types


def run_python_file(working_directory, file_path, args=None):
    abs_path = os.path.abspath(working_directory)
    full_path = os.path.normpath(os.path.join(abs_path, file_path))
    valid_target_dir = os.path.commonpath([abs_path, full_path])
    try:
        if abs_path != valid_target_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        
        if not os.path.isfile(full_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        
        if not full_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
        
        command = ["python", full_path]

        if args:
            command.extend(args)

        completed_command = subprocess.run(
            command,
            capture_output=True, 
            text=True,
            timeout=30,
            )
        
        if completed_command.returncode != 0:
            return f"Process exited with code {completed_command.returncode}"
        
        if not completed_command.stderr and not completed_command.stdout:
            return "No output produced"
        else: return(
            f"STDOUT: {completed_command.stdout}" 
            f"STDERR: {completed_command.stderr}"
         )

    except Exception as err:
        return f"Error: executing Python file: {err}"


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Run's a python file",
    parameters=types.Schema(
        required=["file_path"],
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path of the file relative to the working directory",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="Optional list of command line arguments to pass to the python script",
                items=types.Schema(type=types.Type.STRING)
            )
        },
    ),
)                  
        


