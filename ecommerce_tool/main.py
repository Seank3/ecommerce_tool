# main.py
import os
import sys
import logging
from cli.interface import CLI

if __name__ == "__main__":
    cli_app = CLI()
    cli_app.run_cli()