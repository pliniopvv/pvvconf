import logging
import subprocess
from repository.GenericConfiguration import GenericConfiguration

logger = logging.getLogger(__name__)


def _write_desktop_entry(path, name, exec_path, icon_path, comment=""):
    content = (
        "[Desktop Entry]\n"
        f"Name={name}\n"
        f"Comment={comment}\n"
        f"Exec={exec_path}\n"
        f"Icon={icon_path}\n"
        "StartupNotify=true\n"
        "Terminal=false\n"
        "Type=Application\n"
        "Categories=GNOME;GTK;Core;Documentation;Utility;\n"
    )
    with open(path, "w") as f:
        f.write(content)


class GodotConfiguration(GenericConfiguration):
    def __init__(self):
        super().__init__()

    def install(self):
        logger.info("Installing Godot...")
        subprocess.run(["wget", "https://downloads.godotengine.org/?version=4.6.1&flavor=stable&slug=linux.x86_64.zip&platform=linux.64", "-O", "godot.zip"], cwd="/tmp", check=True)
        subprocess.run(["wget", "https://w7.pngwing.com/pngs/22/570/png-transparent-godot-game-engine-computer-software-github-free-and-open-source-software-engine-3d-computer-graphics-video-game-transport.png", "-O", "Godot.png"], cwd="/tmp", check=True)
        subprocess.run(["sudo", "mkdir", "-p", "/opt/godot"], check=True)
        subprocess.run(["sudo", "unzip", "godot.zip", "-d", "/opt/godot"], cwd="/tmp", check=True)
        subprocess.run(["sudo", "cp", "Godot.png", "/opt/godot/Godot.png"], cwd="/tmp", check=True)
        _write_desktop_entry("/usr/share/applications/Godot.desktop", "Godot", "/opt/godot/Godot", "/opt/godot/Godot.png", "IDE Godot")

    def uninstall(self):
        logger.info("Uninstalling Godot...")
        subprocess.run(["sudo", "rm", "-rf", "/opt/godot"], check=True)
        subprocess.run(["sudo", "rm", "-f", "/usr/share/applications/Godot.desktop"], check=True)
