import os


def write_file(working_directory, file_path, content):
    abs_path = os.path.abspath(working_directory)
    target_path = os.path.normpath(os.path.join(abs_path, file_path))

    if os.path.commonpath([abs_path, target_path]) != abs_path:
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

    if os.path.isdir(target_path):
        return f'Error: Cannot write to "{file_path}" as it is a directory'

    os.makedirs(os.path.dirname(target_path), exist_ok=True)

    try:
        with open(target_path, "w", encoding="utf-8") as f:
            written = f.write(content)

        return f'Successfully wrote to "{file_path}" ({written} characters written)'

    except Exception as e:
        return f"Error: {e}"
