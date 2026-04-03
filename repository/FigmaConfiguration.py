import logging
import subprocess
from repository.GenericConfiguration import GenericConfiguration

logger = logging.getLogger(__name__)


class FigmaConfiguration(GenericConfiguration):
    def __init__(self):
        super().__init__()

    def install(self):
        logger.info("Installing Figma (snap)...")
        subprocess.run(["sudo", "snap", "install", "figma-linux"], check=True)

    def uninstall(self):
        logger.info("Uninstall Figma")
        subprocess.run(["sudo", "snap", "remove", "figma-linux"], check=True)
