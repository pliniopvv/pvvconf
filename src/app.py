import os
import sys
import importlib.util
from os import path
from pathlib import Path

root = Path(__file__).parent.parent.resolve()
if str(root) not in sys.path:
    sys.path.insert(0, str(root))

import logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def load_modules_from_folder(folder_path):
    modules = {}
    for filename in os.listdir(folder_path):
        if filename.endswith(".py") and not filename in ["__init__.py", "GenericConfiguration.py"]:
            module_name = filename[:-3]  # remove .py
            file_path = os.path.join(folder_path, filename)

            spec = importlib.util.spec_from_file_location(module_name, file_path)
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)

            modules[module_name] = module
    return modules

class SysConfig():
    def __init__(self):
        if not os.path.exists('repository'):
            os.makedirs('repository')
        self.modules = self._load_repository()
        for module_name in self.modules:
            logger.info(f"Loaded module: {module_name}")

    def _load_repository(self):
        return load_modules_from_folder(path.join(root, 'repository'))

def main():
    logger.info("Starting SysConfig application...")
    app = SysConfig()
    logger.info("SysConfig application initialized successfully.")

if __name__ == "__main__":
    main()