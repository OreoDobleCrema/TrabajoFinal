"""Prepara la demostración local desde cualquier carpeta y arranca Django."""
from pathlib import Path
import os
import subprocess
import sys
import venv

raiz = Path(__file__).resolve().parent
entorno = raiz / '.venv'
python = entorno / ('Scripts/python.exe' if os.name == 'nt' else 'bin/python')


def ejecutar(*args):
    subprocess.run([str(python), *args], cwd=raiz, check=True)


if __name__ == '__main__':
    if not python.exists():
        venv.create(entorno, with_pip=True)
    ejecutar('-m', 'pip', 'install', '-r', str(raiz / 'requirements.txt'))
    ejecutar('manage.py', 'migrate')
    ejecutar('manage.py', 'preparar_equipo')
    ejecutar('manage.py', 'runserver')
