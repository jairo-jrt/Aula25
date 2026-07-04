import pandas as pd
import polars as pl
from datetime import datetime
import os

SOURCE_DATA = './../DATA/'

try:
    start = datetime.now()

    df_scan = pl.scan_parquet(SOURCE_DATA + 'bolsa_familia.parquet')

    print(df_scan)

    df_bolsa_familia = df_scan.collect()

    print(df_bolsa_familia.head())
    
    end = datetime.now()

    print(f'Runtime: {end - start}')

except Exception as e:
    print(f'Erro ao ler arquivo parquet: {e}')