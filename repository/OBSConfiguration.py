import logging
import subprocess
from repository.GenericConfiguration import GenericConfiguration

logger = logging.getLogger(__name__)


class OBSConfiguration(GenericConfiguration):
    def __init__(self):
        super().__init__()

    def install(self):
        logger.info("Installing OBS Studio...")
        subprocess.run(["sudo", "add-apt-repository", "-y", "ppa:obsproject/obs-studio"], check=True)
        subprocess.run(["sudo", "apt-get", "update"], check=True)
        subprocess.run(["sudo", "apt-get", "install", "-y", "ffmpeg", "obs-studio"], check=True)

    def uninstall(self):
        logger.info("Uninstall OBS Studio...")
        subprocess.run(["sudo", "apt-get", "remove", "-y", "obs-studio"], check=True)
