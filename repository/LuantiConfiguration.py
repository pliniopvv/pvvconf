import logging
import subprocess
from repository.GenericConfiguration import GenericConfiguration

logger = logging.getLogger(__name__)


class LuantiConfiguration(GenericConfiguration):
    def __init__(self):
        super().__init__()

    def install(self):
        logger.info("Installing Minetest (luanti)")
        subprocess.run(["sudo", "add-apt-repository", "-y", "ppa:minetestdevs/stable"], check=True)
        subprocess.run(["sudo", "apt-get", "update"], check=True)
        subprocess.run(["sudo", "apt-get", "install", "-y", "minetest"], check=True)

    def uninstall(self):
        logger.info("Uninstalling Minetest (luanti)")
        subprocess.run(["sudo", "apt-get", "remove", "-y", "minetest"], check=True)
