import os
from pathlib import Path


ENV_FILE = Path(__file__).resolve().parent.parent / ".env"


def load_env_file(path=ENV_FILE):
    if not path.exists():
        return

    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue

        name, value = line.split("=", 1)
        name = name.strip()
        value = value.strip().strip("\"").strip("'")
        if name and name not in os.environ:
            os.environ[name] = value


def get_twelve_data_api_key():
    load_env_file()
    api_key = os.environ.get("TWELVE_DATA_API_KEY")
    if not api_key or api_key == "votre_cle_api_ici":
        raise RuntimeError(
            "TWELVE_DATA_API_KEY n'est pas configure. "
            "Definissez-le dans l'environnement ou dans le fichier .env a la racine du depot."
        )
    return api_key
