import os
from google.genai import types

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Creates or overwrites file with the provided context.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Location of file to create or overwrite, relative to working directory."
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content to write to file"
            )
        },
    ),
)


def write_file(working_directory, file_path, content):
    try:
        abspath = os.path.abspath(working_directory)
        fullpath = os.path.normpath(os.path.join(abspath,file_path))

        if os.path.commonpath([abspath,fullpath]) != abspath:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

        if os.path.isdir(fullpath):
            print(fullpath)
            return f'Error: Cannot write to "{file_path}" as it is a directory'

        os.makedirs(os.path.dirname(fullpath),exist_ok=True)
        with open(fullpath,"w") as f:
            f.write(content)
    except Exception as e:
        return f"Error: {e}"
    return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
