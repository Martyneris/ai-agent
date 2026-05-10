import os
from google.genai import types

def write_file(working_directory, file_path, content):
    try:
        working_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_abs, file_path))
        valid_dir = os.path.commonpath([working_abs, target_dir]) == working_abs
        parent_dir = os.path.dirname(target_dir)

        print(f"target_dir: {target_dir}")
        print(f"isdir: {os.path.isdir(target_dir)}")
    
        if not valid_dir:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        if os.path.isdir(target_dir): 
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        
        os.makedirs(parent_dir, exist_ok=True)

        with open(target_dir, "w") as f:
            f.write(content)
            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as e:
        return f"Error: {e}"
    
schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes to a file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to read, relative to the working directory",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="new content to write to the file"
            )
        },
    ),
)