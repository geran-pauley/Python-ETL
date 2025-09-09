import pandas as pd
import sqlalchemy
import psycopg2
import shutil
import glob
import os
from sqlalchemy import create_engine
from sqlalchemy import URL
from sqlalchemy.ext.declarative import declarative_base

from sqlalchemy import select


url_object = URL.create(
    "postgresql+psycopg2",
    username="postgres",
    password="admin",
    host="",
    port=5432,
    database="LottoAutoImport"
)

engine = create_engine(url_object)
Base = declarative_base()

class LottoData(Base):
    __tablename__ = 'LottoData'
    id = sqlalchemy.Column(sqlalchemy.Integer, primary_key=True, autoincrement=True)
    STABR = sqlalchemy.Column(sqlalchemy.String)
    CITY = sqlalchemy.Column(sqlalchemy.String)
    ZIP = sqlalchemy.Column(sqlalchemy.Integer)
    STARTDATE = sqlalchemy.Column(sqlalchemy.Date, nullable=False)

file_dir = r'C:\Users\Geran\Documents\Python Project'
archive_dir = r"C:\Users\Geran\Documents\Python Project\archive"

csv_files = glob.glob(os.path.join(file_dir, "*.csv"))
dfs = [pd.read_csv(f, encoding='latin-1') for f in csv_files]

for csv_file, df in zip(csv_files, dfs):
    table_name = 'LottoData'
    cols_to_import = ['STABR', 'CITY', 'ZIP', 'STARTDAT']
    # Select only the specified columns, drop others
    df_selected = df.reindex(columns=cols_to_import)
    df_selected.to_sql(table_name, engine, if_exists='append', index=False)
    print(df_selected.head())
    try:
        shutil.move(csv_file, archive_dir)
        print(f"Moved file {csv_file} to {archive_dir}")
    except FileNotFoundError:
        print(f"Error: '{csv_file}' not found.")
    except Exception as e:
        print(f"An error occurred: {e}")
