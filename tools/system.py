import os
import subprocess
from .base import Tool

def execute_command(command: str, cwd: str = ".") -> str:
    try:
        result = subprocess.run(
            command, 
            cwd=cwd, 
            shell=True, 
            capture_output=True, 
            text=True
        )
        output = f"Exit code: {result.returncode}\n"
        if result.stdout:
            output += f"STDOUT:\n{result.stdout}\n"
        if result.stderr:
            output += f"STDERR:\n{result.stderr}\n"
        return output
    except Exception as e:
        return f"Error executing command: {str(e)}"

def read_file(filepath: str) -> str:
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            return f.read()
    except Exception as e:
        return f"Error reading file: {str(e)}"

def write_file(filepath: str, content: str) -> str:
    try:
        # Create directory if it doesn't exist
        os.makedirs(os.path.dirname(os.path.abspath(filepath)), exist_ok=True)
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(content)
        return f"Successfully wrote to {filepath}"
    except Exception as e:
        return f"Error writing file: {str(e)}"

# Define the Tool objects to be exported
run_command_tool = Tool(
    name="run_command",
    description="Executes a system command in the shell and returns the output. Use this to run scripts, git commands, list directories, etc.",
    parameters={
        "command": {
            "type": "string",
            "description": "The command to execute"
        },
        "cwd": {
            "type": "string",
            "description": "The directory to execute the command in. Defaults to the current directory."
        }
    },
    execute_fn=execute_command
)

read_file_tool = Tool(
    name="read_file",
    description="Reads the contents of a file from the local filesystem.",
    parameters={
        "filepath": {
            "type": "string",
            "description": "The absolute or relative path to the file."
        }
    },
    execute_fn=read_file
)

write_file_tool = Tool(
    name="write_file",
    description="Writes content to a file. Overwrites if the file already exists.",
    parameters={
        "filepath": {
            "type": "string",
            "description": "The path to the file."
        },
        "content": {
            "type": "string",
            "description": "The content to write into the file."
        }
    },
    execute_fn=write_file
)

SYSTEM_TOOLS = [run_command_tool, read_file_tool, write_file_tool]
