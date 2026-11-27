"""Arranque local del proyecto. Ejecutar con py iniciar.py en Windows."""
import os
from pathlib import Path
import subprocess
import sys
import venv

RAIZ = Path(__file__).resolve().parent


def main():
    if sys.version_info < (3, 10):
        raise SystemExit("Instala Python 3.10 o posterior. Se recomienda Python 3.12.")
    entorno = RAIZ / ".venv"
    python = entorno / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
    if not python.exists():
        print("Creando el entorno virtual del proyecto…", flush=True)
        venv.EnvBuilder(with_pip=True).create(entorno)
    subprocess.run([python, "-m", "pip", "install", "--disable-pip-version-check",
                    "-r", "requirements.txt"], cwd=RAIZ, check=True)
    subprocess.run([python, "manage.py", "preparar_demo"], cwd=RAIZ, check=True)
    print("Abre http://127.0.0.1:8000/ en el navegador. Para detener, presiona Ctrl+C.", flush=True)
    subprocess.run([python, "manage.py", "runserver", "127.0.0.1:8000"], cwd=RAIZ, check=True)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        pass
    except subprocess.CalledProcessError as error:
        sys.exit(error.returncode)
