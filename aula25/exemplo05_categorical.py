import polars as pl
from datetime import datetime

SOURCE_DATA = './../DATA/BOLSA_FAMILIA'

try:
    start = datetime.now()

    # uso do categorical para melhor performance

    df_scan = (
        pl.scan_parquet(SOURCE_DATA + 'bolsa_familia.parquet')
        .select(['NOME MUNICÍPIO', 'VALOR PARCELA'])
        .with_columns([
            pl.col('NOME MUNICÍPIO').cast(pl.Categorical)
        ])
        .group_by('NOME MUNICÍPIO')
        .agg(pl.col('VALOR PARCELA').sum())
        .sort('VALOR PARCELA', descending=True)
    )

    print(df_scan.explain(optimized=True))

    df_bolsa_familia = df_scan.collect()

    print(df_bolsa_familia.head())
        
    end = datetime.now()

    print(f'Runtime: {end - start}')

except Exception as e:
    print(f'Erro ao ler arquivo parquet: {e}')