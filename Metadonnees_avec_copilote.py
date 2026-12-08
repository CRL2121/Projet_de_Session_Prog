from pathlib import Path
import pandas as pd
import geopandas as gpd
import rasterio
import os
import zipfile
import re

# on définit le répertoire à parcourir
# on pourra aussi parcourir les sous-répertoires
SCRIPT_DIR = Path(__file__).resolve().parent
DATA_DIR = SCRIPT_DIR

print("Dossier du script :", SCRIPT_DIR)
print("Dossier des données :", DATA_DIR)
print("Dossier existe :", DATA_DIR.exists())
print("Contenu du dossier :", list(DATA_DIR.iterdir()))

COLONNES_TABLEAU = [
    "nom du fichier",
    "date d'acquisition",
    "format",
    "SCR",
    "emprise",
    "résolution",
    "nombre de bande",
    "type",
    "nombre d'entités",
    "type de géométrie",
]


def date_acquisition(file_path):
    """Extraire une date ou une année du nom du fichier."""
    nom = Path(file_path).name

    correspondance = re.search(r"(20\d{2})[-_]?(0[1-9]|1[0-2])[-_]?(0[1-9]|[12]\d|3[01])", nom)
    if correspondance:
        return f"{correspondance.group(1)}-{correspondance.group(2)}-{correspondance.group(3)}"

    correspondance = re.search(r"(19|20)\d{2}", nom)
    if correspondance:
        return correspondance.group(0)

    return ""


def ligne_base(file_path, format_fichier):
    return {
        "nom du fichier": Path(file_path).name,
        "date d'acquisition": date_acquisition(file_path),
        "format": format_fichier,
        "SCR": "",
        "emprise": "",
        "résolution": "",
        "nombre de bande": "",
        "type": "",
        "nombre d'entités": "",
        "type de géométrie": "",
    }


def process_csv(file_path):
    print(f"Traitement du fichier CSV : {file_path}")
    df = pd.read_csv(file_path, sep=None, engine="python")
    ligne = ligne_base(file_path, "CSV")
    ligne["type"] = "tabulaire"
    ligne["nombre d'entités"] = len(df)
    ligne["nombre de colonnes"] = len(df.columns)
    return ligne


def process_txt(file_path):
    print(f"Traitement du fichier TXT : {file_path}")
    df = pd.read_csv(file_path, delimiter='\t')
    ligne = ligne_base(file_path, "TXT")
    ligne["type"] = "tabulaire"
    ligne["nombre d'entités"] = len(df)
    return ligne


def process_gpkg(file_path):
    print(f"Traitement du fichier GPKG : {file_path}")
    gdf = gpd.read_file(file_path)
    ligne = ligne_base(file_path, "GPKG")
    ligne["SCR"] = str(gdf.crs) if gdf.crs is not None else ""
    ligne["emprise"] = tuple(round(float(v), 6) for v in gdf.total_bounds).__str__()
    ligne["type"] = "vecteur"
    ligne["nombre d'entités"] = len(gdf)
    ligne["type de géométrie"] = ", ".join(sorted(gdf.geom_type.dropna().unique()))
    return ligne
    


# fonction pour traiter les fichiers zip
def process_zip(file_path):
    print(f"Traitement du fichier ZIP : {file_path}")
    # Ajoutez ici le code spécifique pour traiter les fichiers ZIP
    # Vous pouvez utiliser la bibliothèque zipfile pour extraire et traiter les fichiers à l'intérieur
    results = []

    with zipfile.ZipFile(file_path, 'r') as zip_ref:
        extraction_dir = SCRIPT_DIR / "extracted_files"
        zip_ref.extractall(extraction_dir)
        for extracted_file in zip_ref.namelist():
            extracted_file_path = extraction_dir / extracted_file
            suffix = extracted_file.lower()
            if suffix.endswith(".csv"):
                metadata = process_csv(extracted_file_path)
            elif suffix.endswith(".txt"):
                metadata = process_txt(extracted_file_path)
            elif suffix.endswith(".gpkg"):
                metadata = process_gpkg(extracted_file_path)
            elif suffix.endswith(".tif"):
                metadata = process_tif(extracted_file_path)
            else:
                continue
            results.append(metadata)

    return results
            
            
# fonction pour traiter des fichiers tif
def process_tif(file_path):
    print(f"Traitement du fichier TIF : {file_path}")
    with rasterio.open(file_path) as src:
        ligne = ligne_base(file_path, "TIF")
        ligne["SCR"] = str(src.crs) if src.crs is not None else ""
        ligne["emprise"] = tuple(round(float(v), 6) for v in src.bounds).__str__()
        ligne["résolution"] = f"{round(src.res[0], 6)} x {round(src.res[1], 6)}"
        ligne["nombre de bande"] = src.count
        ligne["type"] = str(src.dtypes[0])
        return ligne



# parcourir le répertoire et ses sous-répertoires
results = []
for root, dirs, files in os.walk(DATA_DIR):
    for file in files:
        file_path = os.path.join(root, file)
        if file.lower() == "metadata_results.csv":
            continue
        lower_file = file.lower()
        if lower_file.endswith(".txt"):
            metadata = process_txt(file_path)
        elif lower_file.endswith(".csv"):
            metadata = process_csv(file_path)
        elif lower_file.endswith(".gpkg"):
            metadata = process_gpkg(file_path)
        elif lower_file.endswith(".zip"):
            metadata = process_zip(file_path)
            if metadata:
                results.extend(metadata)
            continue
        elif lower_file.endswith(".tif"):
            metadata = process_tif(file_path)
        else:
            continue
        results.append(metadata)

print("Nombre de résultats :", len(results))
print("Résultats :", results)

# Afficher les métadonnées
tableau_metadonnees = pd.DataFrame(results, columns=COLONNES_TABLEAU)
print(tableau_metadonnees.to_string(index=False))

# Exporter en CSV
tableau_metadonnees.to_csv("metadata_results.csv", index=False)