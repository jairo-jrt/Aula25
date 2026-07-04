import pandas as pd
import polars as pl
from datetime import datetime
import os

SOURCE_DATA = './../DATA/'

try:
    start = datetime.now()

    lazy_bolsa_familia = pl.read_parquet(SOURCE_DATA + 'bolsa_familia.parquet').lazy()
    # lazy_bolsa_familia = pl.scan_parquet(SOURCE_DATA + 'bolsa_familia.parquet')
    # print(lazy_bolsa_familia)

    lazy_bolsa_familia = lazy_bolsa_familia.select(
        'NOME MUNICÍPIO', 'VALOR PARCELA'
    )

    lazy_bolsa_familia = lazy_bolsa_familia.group_by(
        'NOME MUNICÍPIO'
    ).agg(
        pl.col('VALOR PARCELA').sum()
    )

    lazy_bolsa_familia = lazy_bolsa_familia.sort(by='VALOR PARCELA', descending=True)

    df_bolsa_familia = lazy_bolsa_familia.collect()
    
    print(df_bolsa_familia)
        
    end = datetime.now()

    print(f'Runtime: {end - start}')

except Exception as e:
    print(f'Erro ao ler arquivo parquet: {e}')