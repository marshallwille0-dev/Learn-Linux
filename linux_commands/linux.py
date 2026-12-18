
import os


# Virtual game directory
folder_root = []
log = "~"
distro = None
pm = None
packages = None

def mkdir(parameters):
    global folder_root

    if not parameters:
        print("mkdir: missing operand")
        return

    for name in parameters:
        if name in folder_root:
            print(f"mkdir: cannot create directory '{name}': File exists")
        else:
            folder_root.append(name)
            print(f"Directory '{name}' created.")


def ls(flags=None, parameters=None):
    if flags is None:
        flags = []

    if parameters is None:
        parameters = []

    if not folder_root:
        print("Directory is empty.")
        return

    for name in folder_root:
        print(name)

def cd(parameters):
    global log

    if not parameters:
        print("cd: folder not named")
        return False

    if not parameters[0] in folder_root:
        print(f"cd: folder not found '{parameters}': File non-existent")
    else:

     log=f"{log}/{parameters[0]}"
     return True

def execute(cmd, flags, parameters):
    if cmd == "mkdir":
        mkdir(parameters)

    elif cmd == "ls":
        ls(flags, parameters)

    elif cmd == "cd":
        cd(parameters)

    else:
        print(f"bash: {cmd}: command not found")
