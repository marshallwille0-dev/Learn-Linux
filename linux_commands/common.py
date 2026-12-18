
import shlex


def parse_command(command):
    parts = shlex.split(command)

    if not parts:
        return None, [], []

    cmd = parts[0]
    flags = []
    parameters = []

    for part in parts[1:]:

        # Long flags: --all, --help
        if part.startswith("--"):
            flags.append(part)

        # Short and combined flags: -l, -la, -lah
        elif part.startswith("-") and len(part) > 1:
            for flag in part[1:]:
                flags.append("-" + flag)

        # Positional parameters: Folder, file.txt
        else:
            parameters.append(part)

    return cmd, flags, parameters
