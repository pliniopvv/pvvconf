import logging
import subprocess
from repository.GenericConfiguration import GenericConfiguration

logger = logging.getLogger(__name__)


class HeroicGamesConfiguration(GenericConfiguration):
    def __init__(self):
        super().__init__()

    def install(self):
        logger.info("Installing Heroic Games Launcher...")
        subprocess.run(["wget", "https://github.com/Heroic-Games-Launcher/HeroicGamesLauncher/releases/download/v2.19.1/Heroic-2.19.1-linux-amd64.deb", "-O", "heroic_games.deb"], cwd="/tmp", check=True)
        subprocess.run(["sudo", "apt-get", "install", "-y", "./heroic_games.deb"], cwd="/tmp", check=True)

    def uninstall(self):
        logger.info("Uninstalling Heroic Games Launcher...")
        subprocess.run(["sudo", "apt-get", "remove", "-y", "heroic-games-launcher"], check=True)
