import logging
import os
import sys
import importlib.util
from os import path
from pathlib import Path

from ppas import listar_repositorios, remover_repositorio, verificar_repositorios
import typer

app = typer.Typer()

root = Path(__file__).parent.parent.resolve()
if str(root) not in sys.path:
    sys.path.insert(0, str(root))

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
        self.modules = []
        if not os.path.exists('repository'):
            os.makedirs('repository')
        self.modules = self._load_repository()
        for module_name in self.modules:
            logger.info(f"Loaded module: {module_name}")

    def install(self):
        for module in self.modules:
            logger.info(f"Installing {module}")
            module.install()
            logger.info(f"Finish install {module}")

    def uninstall(self):
        for module in self.modules:
            logger.info(f"Uninstalling {module}")
            module.uninstall()
            logger.info(f"Finish install {module}")

    def _load_repository(self):
        return load_modules_from_folder(path.join(root, 'repository'))


@app.command()
def sysconfig():
    logger.info("Starting SysConfig application...")
    sys = SysConfig()
    sys.install()
    logger.info("SysConfig application initialized successfully.")


@app.command(name="apt-repos")
def apt_repos():
    repos = listar_repositorios()
    problemas = verificar_repositorios(repos)
    print("🔎 Repositórios analisados:", len(repos))
    if problemas:
        print("⚠️ Problemas encontrados:")
        for url, erro in problemas:
            print(f"- {url}: {erro}")

        for url, _ in problemas:
            remover_repositorio(url)
    else:
        print("✅ Todos os repositórios parecem acessíveis.")


def main():
    app()


if __name__ == "__main__":
    app()
