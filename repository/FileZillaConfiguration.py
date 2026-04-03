import logging
import subprocess
from repository.GenericConfiguration import GenericConfiguration

logger = logging.getLogger(__name__)


class FileZillaConfiguration(GenericConfiguration):
    def __init__(self):
        super().__init__()

    def install(self):
        logger.info("Installing FileZilla...")
        subprocess.run(["wget", "https://dl4.cdn.filezilla-project.org/client/FileZilla_3.59.0_x86_64-linux-gnu.tar.bz2?h=IwfDKBKt1Pb7paLD0l0PMA&x=1653004637", "-O", "filezilla.tar.bz"], cwd="/tmp", check=True)
        subprocess.run(["tar", "-xjf", "filezilla.tar.bz"], cwd="/tmp", check=True)
        subprocess.run(["sudo", "mv", "FileZilla3", "/opt"], cwd="/tmp", check=True)
        subprocess.run(["sudo", "cp", "filezilla.png", "/opt/FileZilla3/filezilla.png"], cwd="/tmp", check=True)

    def uninstall(self):
        logger.info("Uninstalling FileZilla...")
        subprocess.run(["sudo", "rm", "-rf", "/opt/FileZilla3"], check=True)
