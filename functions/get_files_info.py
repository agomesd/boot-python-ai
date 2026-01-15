import os


def get_files_info(working_directory, directory="."):
    abs_path = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(abs_path, directory))
    valid_target_dir = os.path.commonpath([abs_path, target_dir]) == abs_path

    if valid_target_dir == False:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

    if not os.path.isdir(target_dir):
        return f'Error: "{directory}" does not exist'

    dir_list = os.listdir(target_dir)
    str_list = []
    for filename in dir_list:
        filepath = os.path.join(target_dir, filename)
        is_dir = os.path.isdir(filepath)
        file_size = os.path.getsize(filepath)
        str_list.append(f"- {filename}: file_size={file_size}, is_dir={is_dir}")
    str = "\n".join(str_list)
    return str
