import os
import subprocess


def run_python_file(working_directory, file_path, args=None):
    abs_path = os.path.abspath(working_directory)
    target_path = os.path.normpath(os.path.join(abs_path, file_path))
    is_valid_path = os.path.commonpath([abs_path, target_path]) == abs_path

    if is_valid_path == False:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

    if not os.path.isfile(target_path):
        return f'Error: "{file_path}" does not exist or is not a regular file'

    if file_path.split(".")[-1] != "py":
        return f'Error: "{file_path}" is not a Python file'

    command = ["python", target_path]
    if args:
        command.extend(args)
    try:
        completed_process = subprocess.run(
            command, text=True, timeout=30, capture_output=True
        )
        if completed_process.returncode != 0:
            return f"Process exited with code {completed_process.returncode}"
        if not completed_process.stderr and not completed_process.stdout:
            return "No output produced"

        return f"STDOUT: {completed_process.stdout}\nSTDERR: {completed_process.stderr}"
    except Exception as e:
        return f"Error: executing Python file: {e}"
