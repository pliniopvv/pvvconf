import logging
import subprocess
from repository.GenericConfiguration import GenericConfiguration

logger = logging.getLogger(__name__)


class PyenvConfiguration(GenericConfiguration):
    def __init__(self):
        super().__init__()

    def install(self):
        logger.info("Installing pyenv prerequisites and pyenv...")
        subprocess.run(["sudo", "apt", "install", "-y", "build-essential", "libssl-dev", "zlib1g-dev", "libbz2-dev", "libreadline-dev", "libsqlite3-dev", "wget", "curl", "llvm", "libncurses5-dev", "libncursesw5-dev", "xz-utils", "tk-dev", "libffi-dev", "liblzma-dev", "python3-openssl", "git"], check=True)
        subprocess.run(["bash", "-lc", "curl -fsSL https://pyenv.run | bash"], shell=True, check=True)
        self.config_pyenv()

    def config_pyenv(self):
        bashrc = "~/.bashrc"
        with open(bashrc, "a") as f:
            f.write("\nexport PYENV_ROOT=\\\"$HOME/.pyenv\\\"\n")
            f.write("[[ -d $PYENV_ROOT/bin ]] && export PATH=\\\"$PYENV_ROOT/bin:$PATH\\\"\n")
            f.write("eval \"$(pyenv init - bash)\"\n")

    def uninstall(self):
        logger.info("Uninstalling pyenv...")
        subprocess.run(["rm", "-rf", "~/.pyenv"], shell=True, check=True)
