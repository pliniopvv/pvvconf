from repository.GenericConfiguration import GenericConfiguration

import logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class TestConfiguration(GenericConfiguration):
    def __init__(self):
        super().__init__()

    def install(self):
        logger.info("Installing Test Configuration...")

    def preinstall(self):
        logger.info("Pre-installing Test Configuration...")

    def postinstall(self):
        logger.info("Post-installing Test Configuration...")
    
    def uninstall(self):
        logger.info("Uninstalling Test Configuration...")