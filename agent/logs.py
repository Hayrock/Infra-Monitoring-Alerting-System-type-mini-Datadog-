"""
System monitoring and log analysis module.

This module provides functions to:
- Detect the Linux distribution of the system
- Read system log files depending on the distribution
- Log system information using a structured logging system

Supported distributions:
- Debian
- Fedora

It is designed for system diagnostics and basic monitoring purposes.
"""

import os
import logging
from pathlib import Path

# Créer un logger
logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)  # Log tous les niveaux à partir de DEBUG

# Créer un handler pour les logs INFO (sans ligne et fichier)
info_handler = logging.StreamHandler()
info_handler.setLevel(logging.INFO)
info_formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
info_handler.setFormatter(info_formatter)

# Créer un handler pour les logs WARNING,
# ERROR, CRITICAL (avec ligne et fichier)
debug_handler = logging.StreamHandler()
debug_handler.setLevel(logging.WARNING)
debug_formatter = logging.Formatter('%(asctime)s - %(levelname)s - '
                                    '%(message)s in %(filename)s '
                                    'at line %(lineno)s')
debug_handler.setFormatter(debug_formatter)

# Créer un FileHandler pour enregistrer les logs dans un fichier
file_handler = logging.FileHandler(Path("agent") / "app_logs.log")
file_handler.setLevel(logging.DEBUG)
file_formatter = logging.Formatter('%(asctime)s - %(levelname)s - '
                                   '%(message)s in %(filename)s '
                                   'at line %(lineno)s')
file_handler.setFormatter(file_formatter)

# Ajouter les handlers au logger
logger.addHandler(info_handler)
logger.addHandler(debug_handler)
logger.addHandler(file_handler)


def detect_distrib() -> str:
    """
    Detect the Linux distribution of the system by reading /etc/os-release.

    Returns:
        str: Linux distribution ID (e.g. 'debian', 'fedora').

    Raises:
        FileNotFoundError: If /etc/os-release cannot be found.
        Exception: For unexpected errors during file reading or parsing.
    """
    path = os.path.join("/", "etc", "os-release")
    try:
        logger.info("Trying to access %s", path)
        with open(path, 'r', encoding="UTF-8") as file:
            data = file.read()
            logger.info("File content successfully read from %s", path)
            for line in data.split("\n"):
                if not line or line.startswith("#"):
                    continue
                name, value = line.split("=", 1)
                if name == "ID":
                    value = value.removeprefix("\"")
                    value = value.removesuffix("\"")
                    logger.info("Linux distribution: %s", value.capitalize())
                    return value

    except FileNotFoundError as exc:
        logger.error("File not found at '/etc/os-release'.")
        raise FileNotFoundError("The file '/etc/os-release'"
                                " could not be found.") from exc
    except Exception as e:
        logger.error("An unexpected error occurred: %s", e)
        raise
    return ""


def read_log(distrib: str) -> None:
    """
    Read system log file depending on the detected Linux distribution.

    Args:
        distrib (str): Linux distribution name (e.g. 'debian', 'fedora').

    Raises:
        RuntimeError: If distribution is not supported.
        PermissionError: If access to log file is denied.
        FileNotFoundError: If the log file does not exist.
        Exception: For unexpected errors during file reading.
    """
    compatible: dict[str, str] = {"fedora": "secure",
                                  "debian": "auth.log"}

    if distrib not in compatible:
        logger.critical("Your linux distribution is not "
                        "compatible with program. "
                        "Only Fedora or Debian are compatible")
        raise RuntimeError(f"Unsupported Linux distribution: {distrib}")
    logger.info("Your distribution is compatible with program.")
    data = os.path.join("/", "var", "log", compatible.get(distrib, ""))
    try:
        logger.info("Trying to access file %s", data)
        with open(data, 'r', encoding="utf-8") as file:
            text = file.read()
            print(text)
            logger.info("File content successfully read from %s", data)
    except PermissionError as exc:
        logger.error("Please relaunch the program with proper permissions, "
                     "e.g. 'sudo python [PROGRAM_NAME].py'")
        raise PermissionError("Permission denied while trying"
                              " to access the log file.") from exc
    except FileNotFoundError as exc:
        logger.error("File not found at '%s'.", data)
        raise FileNotFoundError(f"Log file {data} not found.") from exc
    except Exception as e:
        logger.error("An unexpected error occurred: %s", e)
        raise

# try:
#     distrib_func = detect_distrib()
#     read_log(distrib_func)
# except Exception as e:
#     logger.critical("[ERROR] - '%s'", e)
