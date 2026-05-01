import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=[]):
    abs_working_dir = os.path.abspath(working_directory)
    abs_full_path = os.path.abspath(os.path.join(working_directory,file_path))
    if not abs_full_path.startswith(abs_working_dir):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    if not os.path.exists(abs_full_path):
        return f'Error: File "{file_path}" not found.'
    if not abs_full_path.lower().endswith(".py"):
        return f'Error: "{file_path}" is not a Python file.'
    try:
        # Execute the Python file
        completed_process = subprocess.run(
            ["python3", abs_full_path, *args],
            capture_output=True,
            text=True,
            timeout=30,
            cwd=abs_working_dir
        )

        # Extract outputs
        stdout = completed_process.stdout.strip()
        stderr = completed_process.stderr.strip()
        returncode = completed_process.returncode

        # Build the output string
        output_parts = []
        if stdout:
            output_parts.append(f"STDOUT: {stdout}")
        if stderr:
            output_parts.append(f"STDERR: {stderr}")
        if returncode != 0:
            output_parts.append(f"Process exited with code {returncode}")

        if not output_parts:
            return "No output produced."

        return "\n".join(output_parts)

    except Exception as e:
        return f"Error: executing Python file: {e}"

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a Python file within a specified working directory and returns its output.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the Python file relative to the working directory."
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="Optional list of arguments to pass to the Python script."
            )
        },
        required=["file_path"]
    )
)