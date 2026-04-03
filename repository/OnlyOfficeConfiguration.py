import logging
import subprocess
from repository.GenericConfiguration import GenericConfiguration

logger = logging.getLogger(__name__)


class OnlyOfficeConfiguration(GenericConfiguration):
    def __init__(self):
        super().__init__()

    def install(self):
        logger.info("Installing OnlyOffice...")
        subprocess.run(["wget", "https://download.onlyoffice.com/install/desktop/editors/linux/onlyoffice-desktopeditors_amd64.deb?_ga=2.65486382.1438829286.1652551573-1847889931.1652551573", "-O", "onlyoffice.deb"], check=True)
        subprocess.run(["sudo", "dpkg", "-i", "onlyoffice.deb"], check=True)
        subprocess.run(["sudo", "apt", "--fix-broken", "install", "-y"], check=True)

    def uninstall(self):
        logger.info("Uninstalling OnlyOffice...")
        subprocess.run(["sudo", "apt", "remove", "-y", "onlyoffice-desktopeditors"], check=True)
