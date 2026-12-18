import linux_commands.common as common

cmd, flags, params = common.parse_command("ls -la Folder")

print("Command:", cmd)
print("Flags:", flags)
print("Parameters:", params)
