import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=None):

    try:
        working_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_abs, file_path))
        valid_dir = os.path.commonpath([working_abs, target_dir]) == working_abs
    
        if not valid_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_dir): 
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not file_path.endswith('.py'):
            return f'Error: "{file_path}" is not a Python file'
        
        command = ["python", target_dir]
        if args:
            command.extend(args)

        process = subprocess.run(command, cwd=working_abs, capture_output=True, text=True, timeout=30)
        
        output = ''

        if not process.returncode == 0:
            output += f"Process exited with code {process.returncode}"
        
        if not process.stdout and not process.stderr:
            output += "No output produced"

        if process.stdout:
            output += f"STDOUT:{process.stdout}"

        if process.stderr:
            output += f"STDERR:{process.stderr}"
        

        return output
        

    except Exception as e:
        return f"Error: executing Python file: {e}"
    
schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a python file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to read, relative to the working directory",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="optional array of arguments",
                items=types.Schema(type=types.Type.STRING)
            )
        },
    ),
)