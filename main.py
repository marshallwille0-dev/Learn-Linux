
import linux_commands.common as common
import linux_commands.linux as linux
import saves.save as save_system

# LinQuest initialization
print("Hello, Terminaler!")
print("You have now stepped into LinQuest!")
print("And you definitely can't get out without doing some quests!")
print("----------------------------------------")

save = save_system.load_game()

distro_not_found = True
package_not_found = True

def get_distro():
    global distro_not_found, package_not_found
    while distro_not_found == True:
        distro = input("Choose your distro (Supported: arch, fedora, debian, ubuntu, mint, kali, manjaro): ").lower().strip()
        while package_not_found == True:
            if distro == "debian" or distro == "ubuntu" or distro == "mint" or distro == "kali":
                packman = input("Choose Package Manager: apt or dpkg?: ")
                if packman == "apt":
                    packmang = "apt"
                    package_not_found = False
                elif packman == "dpkg":
                    packmang = "dpkg"
                    package_not_found = False
                else:
                    print("Package Manager not found!")
            elif distro == "fedora":
               packman = input("Choose Package Manager: dnf or rpm(rpmbuild)?: ")
               if packman == "dnf":
                  packmang = "dnf"
                  package_not_found = False
               if packman == "rpm" or packman == "rpmbuild":
                  packmang = "rpm"
                  package_not_found = False
               else:
                  print("Package Manager not found!")
            elif distro == "arch" or distro  == "manjaro":
               packmang = "pacman"
               package_not_found = False
            else:
             print("Linux distro not found in list")
             break
        if package_not_found == False:
            distro_not_found = False
        return distro, packmang

if save:
    print("Save file found!")
    print("Loading progress...")

    stage = save["stage"]
    linux.folder_root = save["filesystem"]["folders"]
    linux.log = save["terminal"]["directory"]
    linux.distro = save["distro"]
    linux.pm = save["packman"]
    linux.packages = save["packages"]

    print(f"Welcome back, Terminaler!")
    print(f"Current stage: {stage}")

else:
    print("Starting a new LinQuest adventure!")

    stage = 1
    linux.folder_root = []
    linux.log = "~"
    distro, packmang = get_distro()

    print("DEBUG:", distro, packmang)
    linux.distro = distro
    linux.pm = packmang

fwed = False
Running = True

# Main game loop
while Running:

    bash_ins = input(linux.log)

    # Parse terminal input
    cmd, flags, params = common.parse_command(bash_ins)

    if cmd is None:
        continue

    # Built-in game commands
    if cmd == "exit":
        print("Thanks for playing LinQuest!")
        Running = False
        continue

    elif cmd == "help":
        print("Available commands:")
        print("  mkdir Foldername")
        print("  ls")
        print("  cd")
        print("  help")
        print("  exit")
        continue

    elif cmd == "dir":
        print("Hey! dir is commonly associated with Windows, not Linux!")
        continue

    # Stage 1
    if stage == 1:

        if not fwed:
            print("\nFirst Mission: Create a folder")
            print("Create a folder using the mkdir command.")
            print("Name the folder Folder.")
            fwed = True

        # Execute Linux command
        linux.execute(cmd, flags, params)

        # Check mission progress
        if cmd == "mkdir" and "Folder" in linux.folder_root:
            foldercreated = True

        elif cmd == "ls" and foldercreated:
            if "Folder" in linux.folder_root:
                print("\nMission completed!")
                stage += 1
                fwed = False

    # Future stages
    elif stage == 2:

       if not fwed:
        print("\nSecond Mission: Move to the directory")
        print("Move to the directory using the cd command")
        fwed = True

       linux.execute(cmd, flags, params)

       if cmd == "cd" and linux.log == "~/Folder":
            print("\nMission completed!")
            stage += 1
            fwed = False

    else:
        print("\nYou have completed the available beta missions!")
        print("See you next time!")
        Running = False


print("\nLinQuest terminated.")

