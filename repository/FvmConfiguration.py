import logging
import subprocess
from repository.GenericConfiguration import GenericConfiguration

logger = logging.getLogger(__name__)


class FvmConfiguration(GenericConfiguration):
    def __init__(self):
        super().__init__()

    def install(self):
        logger.info("Installing FVM (Flutter Version Manager)...")
        subprocess.run(["bash", "-lc", "curl -fsSL https://fvm.app/install.sh | bash"], shell=True, check=True)

    def uninstall(self):
        logger.info("Uninstalling FVM...")
        subprocess.run(["bash", "-lc", "rm -rf ~/.fvm"], shell=True, check=True)
