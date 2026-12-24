from pathlib import Path
import pandas as pd
import geopandas as gpd
import rasterio
import os
import zipfile

# on définit le répertoire à parcourir
# on pourra aussi parcourir les sous-répertoires
DATA_DIR = "data/raw"


# fonction pour traiter les fichiers csv
def process_csv(file_path):
    print(f"Traitement du fichier CSV : {file_path}")
    
    # Ajoutez ici le code spécifique pour traiter les fichiers CSV
    """Extract metadata from a CSV file."""
    df = pd.read_csv(file_path, delimiter=';')  # Assuming comma-separated values

    return {
        "format": "CSV",
        "rows": len(df),
        "columns": len(df.columns),
        "column_names": df.columns.tolist(),
        "data_types": df.dtypes.astype(str).to_dict(),
        "missing_values": df.isna().sum().to_dict(),
    }
    
    
    
# fonction pour traiter les fichiers txt
def process_txt(file_path):
    print(f"Traitement du fichier TXT : {file_path}")
    # Ajoutez ici le code spécifique pour traiter les fichiers TXT
    """Extract metadata from a TXT file."""
    df = pd.read_csv(file_path, delimiter='\t')  # Assuming tab-separated values

    return {
        "format": "TXT",
        "rows": len(df),
        "columns": len(df.columns),
        "column_names": df.columns.tolist(),
        "data_types": df.dtypes.astype(str).to_dict(),
        "missing_values": df.isna().sum().to_dict(),
    }



# fonction pour traiter les fichiers gpkg
def process_gpkg(file_path):
    print(f"Traitement du fichier GPKG : {file_path}")
    # Ajoutez ici le code spécifique pour traiter les fichiers GPKG
    """Extract metadata from a GPKG file."""
    gdf = gpd.read_file(file_path)

    return {
        "format": "GPKG",
        "rows": len(gdf),
        "columns": len(gdf.columns),
        "column_names": gdf.columns.tolist(),
        "data_types": gdf.dtypes.astype(str).to_dict(),
        "missing_values": gdf.isna().sum().to_dict(),
    }
    


# fonction pour traiter les fichiers zip
def process_zip(file_path):
    print(f"Traitement du fichier ZIP : {file_path}")
    # Ajoutez ici le code spécifique pour traiter les fichiers ZIP
    # Vous pouvez utiliser la bibliothèque zipfile pour extraire et traiter les fichiers à l'intérieur
    

    with zipfile.ZipFile(file_path, 'r') as zip_ref:
        zip_ref.extractall("extracted_files")  # Extraire les fichiers dans un répertoire temporaire
        for extracted_file in zip_ref.namelist():
            extracted_file_path = os.path.join("extracted_files", extracted_file)
            if extracted_file.endswith(".csv"):
                process_csv(extracted_file_path)
            elif extracted_file.endswith(".txt"):
                process_txt(extracted_file_path)
            elif extracted_file.endswith(".gpkg"):
                process_gpkg(extracted_file_path)
            elif extracted_file.endswith(".tif"):
                process_tif(extracted_file_path)
            
            
# fonction pour traiter des fichiers tif
def process_tif(file_path):
    print(f"Traitement du fichier TIF : {file_path}")
    # Ajoutez ici le code spécifique pour traiter les fichiers TIF
    """Extract metadata from a TIF file."""
    with rasterio.open(file_path) as src:
        return {
            "format": "TIF",
            "width": src.width,
            "height": src.height,
            "count": src.count,
            "crs": str(src.crs),
            "bounds": src.bounds,
            "dtype": str(src.dtypes[0]),
        }               



# parcourir le répertoire et ses sous-répertoires
results = []
for root, dirs, files in os.walk(DATA_DIR):
    for file in files:
        file_path = os.path.join(root, file)
        # Vérifier le type de fichier 
        # et déclencher le traitement approprié
        if file.endswith(".txt"):
            metadata = process_txt(file_path)
        elif file.endswith(".csv"):
            metadata = process_csv(file_path)
        elif file.endswith(".gpkg"):
            metadata = process_gpkg(file_path)
        elif file.endswith(".zip"):
            metadata = process_zip(file_path)
            if metadata:
                results.extend(metadata)
            continue
        elif file.endswith(".tif"):
            metadata = process_tif(file_path)


# Appeler la fonction pour le dossier des fichiers à traiter
        metadata["filename"] = file
        metadata["path"] = file_path

        results.append(metadata)

# Afficher les métadonnées
tableau_metadonnees = pd.DataFrame(results)
print(tableau_metadonnees)

# Exporter en CSV
tableau_metadonnees.to_csv("metadata_results.csv", index=False)