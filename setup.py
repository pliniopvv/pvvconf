from setuptools import setup, find_packages

setup(
    description='Ferramenta de configuração de aplicativos',
    name='pvvconf',
    version='0.1',
    py_modules=['app'],
    packages=find_packages(where='src'),
    package_dir={"": "src"},
    install_requires=[],
    author='Plínio Pvv',
    entry_points={
        "console_scripts": [
            "pvvconf=app:main"
        ]
    }
)
