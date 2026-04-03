import logging
import subprocess
from repository.GenericConfiguration import GenericConfiguration

logger = logging.getLogger(__name__)


def _write_desktop_entry(path, name, exec_path, icon_path):
    content = (
        "[Desktop Entry]\n"
        f"Name={name}\n"
        f"Comment=IDE {name}\n"
        f"Exec={exec_path}\n"
        f"Icon={icon_path}\n"
        "StartupNotify=true\n"
        "Terminal=false\n"
        "Type=Application\n"
        "Categories=GNOME;GTK;Core;Documentation;Utility;\n"
    )
    with open(path, "w") as f:
        f.write(content)


class Sts4Configuration(GenericConfiguration):
    def __init__(self):
        super().__init__()

    def install(self):
        logger.info("Installing Spring Tool Suite 4...")
        subprocess.run(["wget", "https://download.springsource.com/release/STS4/4.14.1.RELEASE/dist/e4.23/spring-tool-suite-4-4.14.1.RELEASE-e4.23.0-linux.gtk.x86_64.tar.gz", "-O", "sts4.tar.gz"], cwd="/tmp", check=True)
        subprocess.run(["tar", "-xvzf", "sts4.tar.gz"], cwd="/tmp", check=True)
        subprocess.run(["sudo", "mv", "sts-4.14.1.RELEASE", "/opt"], cwd="/tmp", check=True)
        _write_desktop_entry("/usr/share/applications/SpringToolSuite4.desktop", "Spring Tool Suite4", "/opt/sts-4.14.1.RELEASE/SpringToolSuite4", "/opt/sts-4.14.1.RELEASE/icon.xpm")

    def uninstall(self):
        logger.info("Uninstalling Spring Tool Suite 4...")
        subprocess.run(["sudo", "rm", "-rf", "/opt/sts-4.14.1.RELEASE"], check=True)
