import subprocess
import requests
import re

def listar_repositorios():
    """Extrai URLs dos repositórios configurados via apt-cache policy."""
    result = subprocess.run(["apt-cache", "policy"], capture_output=True, text=True)
    urls = set()
    for linha in result.stdout.splitlines():
        # procura por qualquer coisa que comece com http ou https
        match = re.search(r'(https?://[^\s]+)', linha)
        if match:
            urls.add(match.group(1))
    return list(urls)

def verificar_repositorios(urls):
    """Testa se os repositórios estão acessíveis."""
    problemas = []
    for url in urls:
        try:
            resp = requests.head(url, timeout=5)
            if resp.status_code >= 400:
                problemas.append((url, f"Erro HTTP {resp.status_code}"))
        except Exception as e:
            problemas.append((url, f"Falha: {e}"))
    return problemas

import os

def remover_repositorio(url_problema, diretorio="/etc/apt/sources.list.d"):
    """Remove ou comenta entradas de repositórios problemáticos."""
    arquivos = []
    # inclui o sources.list principal
    arquivos.append("/etc/apt/sources.list")
    # inclui todos os .list em sources.list.d
    arquivos.extend([os.path.join(diretorio, f) for f in os.listdir(diretorio) if f.endswith(".list")])

    for arquivo in arquivos:
        try:
            with open(arquivo, "r") as f:
                linhas = f.readlines()
            novas_linhas = []
            alterado = False
            for linha in linhas:
                if url_problema in linha:
                    novas_linhas.append("# REMOVIDO AUTOMATICAMENTE: " + linha)
                    alterado = True
                else:
                    novas_linhas.append(linha)
            if alterado:
                with open(arquivo, "w") as f:
                    f.writelines(novas_linhas)
                print(f"✅ Repositório {url_problema} removido de {arquivo}")
        except Exception as e:
            print(f"⚠️ Não foi possível editar {arquivo}: {e}")

if __name__ == "__main__":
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
