"""Compatibilidade com o comando histórico de geração do Nexo."""

from pathlib import Path
import subprocess
import sys

if __name__ == "__main__":
    subprocess.run(
        [sys.executable, Path(__file__).with_name("marca.py"), "nexo"], check=True
    )
