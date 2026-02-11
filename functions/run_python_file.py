import os
import subprocess
from google.genai import types


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a python program with command line arguments.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Location of the python program file relative to the working directory."
            ),
            "args": types.Schema(
                type=types.Type.STRING,
                description="Command-line arguments to be passed along with the function."
            )
        },
    ),
)

def run_python_file(working_directory, file_path, args=None):
    try:
        return rpf(working_directory, file_path, args)
    except Exception as e:
        return f"Error: {e}"


def rpf(working_directory, file_path, args):
    abspath = os.path.abspath(working_directory)
    fullpath = os.path.normpath(os.path.join(abspath,file_path))
    if os.path.commonpath([abspath,fullpath]) != abspath:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(fullpath):
        return f'Error: "{file_path}" does not exist or is not a regular file'
    if not fullpath.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file'
    
    command = ["python", fullpath]
    if args != None and len(args) > 0:
        command.extend(args)
    
    copr = subprocess.run(
          command,
          cwd=working_directory,
          text=True,
          timeout = 30,
          capture_output = True
        )
    
    strout = ""
    if copr.returncode != 0:
        strout += f"Process exited with code {copr.returncode}\n"
    if copr.stdout == None and copr.stderr == None:
        strout += "No output produced"
    else:
        if copr.stdout != None:
            strout += "STDOUT: "+copr.stdout+"\n"
        if copr.stderr != None:
            strout += "STDERR: "+copr.stderr+"\n"
    return strout
