import os
from google.genai import types

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="gets the content of a file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to file relative to working directory"
            ),
        },
    ),
)



def get_file_content(working_directory, file_path):
    try:
        abspath = os.path.abspath(working_directory)
        fullpath = os.path.normpath(os.path.join(abspath, file_path))
        if os.path.commonpath([abspath,fullpath]) != abspath:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(fullpath):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        MAX_CHARS = 10000
        fr = ""
        with open(fullpath) as f:
            fr += f.read(MAX_CHARS)
            if f.read(1):
                fr += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
    except Exception as e:
        return f"Error: {e}"

    return fr
