import os
import pandas as pd
import sqlite3

def prepare_sql_database(files_directory, db_path):
    # Connexion à la base SQLite (créée si elle n'existe pas)
    conn = sqlite3.connect(db_path)

    # Liste des fichiers dans le dossier
    for file in os.listdir(files_directory):
        full_path = os.path.join(files_directory, file)
        file_name, file_extension = os.path.splitext(file)

        # Lecture du fichier selon son extension
        if file_extension == ".csv":
            df = pd.read_csv(full_path)
        elif file_extension == ".xlsx":
            df = pd.read_excel(full_path)
        else:
            continue  # ignore les autres fichiers

        # Insertion dans SQLite
        df.to_sql(file_name, conn, if_exists="replace", index=False)
        print(f"Table '{file_name}' insérée dans la base.")

    conn.close()
    print("=== Tous les fichiers ont été importés dans la base SQL ===")


if __name__ == "__main__":
    prepare_sql_database("data/csv_xlsx", "data/sqldb.db")  