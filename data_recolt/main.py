from pathlib import Path
import subprocess
import sys


def main():
    dossier_scripts = Path(__file__).resolve().parent        # .../data_recolt/e-sport
    racine_depot = dossier_scripts.parent.parent  # racine du dépôt
    scripts = (
        "time_series.py",
        "price.py",
    )

    for nom_script in scripts:
        script = dossier_scripts / nom_script
        print(f"Execution de {nom_script}...")
        subprocess.run(
            [sys.executable, str(script)],
            cwd=racine_depot,
            check=True,
        )


if __name__ == "__main__":
    main()
