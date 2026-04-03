import logging
import subprocess
from repository.GenericConfiguration import GenericConfiguration

logger = logging.getLogger(__name__)


class AndroidStudioConfiguration(GenericConfiguration):
    def __init__(self):
        super().__init__()

    def install(self):
        logger.info("Installing Android Studio...")
        subprocess.run(["wget", "https://edgedl.me.gvt1.com/android/studio/ide-zips/2025.3.1.8/android-studio-panda1-patch1-linux.tar.gz", "-O", "android-studio.tar.bz2"], cwd="/tmp", check=True)
        subprocess.run(["tar", "-xf", "android-studio.tar.bz2"], cwd="/tmp", check=True)
        subprocess.run(["sudo", "mv", "android-studio", "/opt"], cwd="/tmp", check=True)

    def uninstall(self):
        logger.info("Uninstall Android Studio...")
        subprocess.run(["sudo", "rm", "-rf", "/opt/android-studio"], check=True)
