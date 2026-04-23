# pvvconf

Ferramenta de configuração de aplicativos para gerenciar instalações e repositórios de múltiplos programas.

## Instalação

```bash
pip install -e .
```

## Uso

```bash
pvvconf sysconfig
pvvconf apt-repos
```

## зависиências

- **typer** - Framework CLI

O projeto utiliza apenas a biblioteca `typer` como зависиcia externa. Demais módulos são da biblioteca padrão Python.

## Funcionalidades

### Módulos de Configuração

O repositório inclui módulos de configuração para os seguintes aplicativos:

| Módulo | Descrição |
|--------|-----------|
| AndroidStudioConfiguration | Configuração do Android Studio |
| EdgeConfiguration | Configuração do Microsoft Edge |
| FigmaConfiguration | Configuração do Figma |
| FileZillaConfiguration | Configuração do FileZilla |
| FvmConfiguration | Configuração do FVM (Flutter Version Manager) |
| GodotConfiguration | Configuração do Godot Engine |
| HeroicGamesConfiguration | Configuração do Heroic Games Launcher |
| LuantiConfiguration | Configuração do Luanti (Minetest) |
| NvmConfiguration | Configuração do NVM (Node Version Manager) |
| OBSConfiguration | Configuração do OBS Studio |
| OnlyOfficeConfiguration | Configuração do OnlyOffice |
| PyenvConfiguration | Configuração do pyenv |
| SdkmanConfiguration | Configuração do SDKMAN |
| SteamConfiguration | Configuração do Steam |
| Sts4Configuration | Configuração do Spring Tool Suite 4 |

## Estrutura do Projeto

```
pvvconf/
├── src/
│   ├── app.py          # Ponto de entrada CLI
│   └── ppas/          # Módulos auxiliares
├── repository/        # Módulos de configuração
└── setup.py           # Configuração do pacote
```

## Autor

Plínio Pvv