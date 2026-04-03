import logging
import subprocess
from repository.GenericConfiguration import GenericConfiguration

logger = logging.getLogger(__name__)


class EdgeConfiguration(GenericConfiguration):
    def __init__(self):
        super().__init__()

    def install(self):
        logger.info("Installing Microsoft Edge...")
        subprocess.run(["curl", "https://packages.microsoft.com/keys/microsoft.asc", "-o", "microsoft.asc"], check=True)
        subprocess.run(["gpg", "--dearmor", "microsoft.asc"], check=True)
        subprocess.run(["sudo", "install", "-o", "root", "-g", "root", "-m", "644", "microsoft.gpg", "/etc/apt/trusted.gpg.d/"], check=True)
        with open("/etc/apt/sources.list.d/microsoft-edge-dev.list", "w") as f:
            f.write("deb [arch=amd64] https://packages.microsoft.com/repos/edge stable main\n")
        subprocess.run(["sudo", "apt", "update"], check=True)
        subprocess.run(["sudo", "apt", "install", "-y", "microsoft-edge-dev"], check=True)

    def uninstall(self):
        logger.info("Uninstall Microsoft Edge...")
        subprocess.run(["sudo", "apt", "remove", "-y", "microsoft-edge-dev"], check=True)
