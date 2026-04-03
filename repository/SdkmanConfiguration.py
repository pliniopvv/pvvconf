import logging
import subprocess
from repository.GenericConfiguration import GenericConfiguration

logger = logging.getLogger(__name__)


class SdkmanConfiguration(GenericConfiguration):
    def __init__(self):
        super().__init__()

    def install(self):
        logger.info("Installing SDKMAN...")
        subprocess.run(["bash", "-lc", "curl -s \"https://get.sdkman.io\" | bash"], check=True, shell=True)

    def uninstall(self):
        logger.info("Uninstalling SDKMAN...")
        subprocess.run(["bash", "-lc", "rm -rf ~/.sdkman"], check=True, shell=True)
