import os
import subprocess
from google.genai import types
from config import MAX_FILE_LENGTH
def get_file_content(working_directory, file_path):
    abs_working_dir = os.path.abspath(working_directory)
    abs_full_path = os.path.abspath(os.path.join(working_directory,file_path))
    if not abs_full_path.startswith(abs_working_dir):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(abs_full_path):
        return f'Error: File not found or is not a regular file: "{file_path}"'
    try :
        with open(abs_full_path,"r") as f:
            contents = f.read()
        if len(contents) > MAX_FILE_LENGTH:
            contents = contents[:MAX_FILE_LENGTH] + f'\n[...File "{file_path}" truncated at {MAX_FILE_LENGTH} characters]'
        return contents
    except Exception as e:
        return f"Error listing files: {e}"

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads the content of a specified file within the working directory, truncated if too long.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file relative to the working directory."
            )
        },
        required=["file_path"]
    )
)