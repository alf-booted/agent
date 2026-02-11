import os
from google.genai import types


schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)


def get_files_info(working_directory, directory="."):
    abspath = os.path.abspath(working_directory)
    fullpath = os.path.normpath(os.path.join(abspath,directory))
    if os.path.commonpath([abspath,fullpath]) != abspath:
        return f'    Error: Cannot list "{directory}" as it is outside the permitted working directory'
    if not os.path.isdir(fullpath):
        return f'    Error: "{directory}" is not a directory'
    rs = ""
    for f in os.listdir(fullpath):
        fpf = os.path.join(fullpath,f)
        rs += f"  - {f}: file_size={os.path.getsize(fpf)} bytes, is_dir={os.path.isdir(fpf)}\n"
    return rs
