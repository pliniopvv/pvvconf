import logging
import subprocess
from repository.GenericConfiguration import GenericConfiguration

logger = logging.getLogger(__name__)


class SteamConfiguration(GenericConfiguration):
    def __init__(self):
        super().__init__()

    def install(self):
        logger.info("Installing Steam...")
        subprocess.run(["wget", "https://cdn.akamai.steamstatic.com/client/installer/steam.deb", "-O", "steam.deb"], cwd="/tmp", check=True)
        subprocess.run(["sudo", "apt-get", "install", "-y", "./steam.deb"], cwd="/tmp", check=True)

    def uninstall(self):
        logger.info("Uninstalling Steam...")
        subprocess.run(["sudo", "apt-get", "remove", "-y", "steam"], check=True)
