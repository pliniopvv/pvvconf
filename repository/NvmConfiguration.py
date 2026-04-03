import logging
import subprocess
from repository.GenericConfiguration import GenericConfiguration

logger = logging.getLogger(__name__)


class NvmConfiguration(GenericConfiguration):
    def __init__(self):
        super().__init__()

    def install(self):
        logger.info("Installing nvm (Node Version Manager)...")
        subprocess.run(["bash", "-lc", "wget -qO- https://raw.githubusercontent.com/nvm-sh/nvm/v0.34.0/install.sh | bash"], check=True, shell=True)

    def uninstall(self):
        logger.info("Uninstalling nvm...")
        subprocess.run(["bash", "-lc", "rm -rf ~/.nvm"], check=True, shell=True)
