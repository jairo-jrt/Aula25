# import pandas as pd
import polars as pl
from datetime import datetime
import os

SOURCE_DATA = './../DATA/'

try:
    start = datetime.now()
    print('\nCarregando dados...')

    lista_arquivos = []
    df_bolsa_familia = None

    lista_dir_arquivos = os.listdir(SOURCE_DATA)
    print(lista_dir_arquivos)

    for arquivo in lista_dir_arquivos:
        if arquivo.endswith('.csv'):
            lista_arquivos.append(arquivo)

    # print(lista_arquivos)
    
    for nome in lista_arquivos:
        print(f'\nProcessando o arquivo {nome}')

        df = pl.read_csv(SOURCE_DATA + nome, separator=';', encoding='iso-8859-1')

        if df_bolsa_familia is None:
            df_bolsa_familia = df
        else:
            df_bolsa_familia = pl.concat([df_bolsa_familia, df])

        del df

        print(f'\nArquivo {nome} processado com sucesso!')
        print(df_bolsa_familia.head())
    
    print(df_bolsa_familia.columns)
    print(df_bolsa_familia.shape)

    df_bolsa_familia = df_bolsa_familia.with_columns(
        pl.col('VALOR PARCELA').str.replace(',', '.').cast(pl.Float64)
    )

    print('\nIniciando a gravação do arquivo parquet...')
    
    df_bolsa_familia.write_parquet(SOURCE_DATA + 'bolsa_familia.parquet')

    print('\nGravação concluída!')

    print(df_bolsa_familia.head())

    end = datetime.now()
    print(f'Runtime: {end - start}')

except Exception as e:
    print(f'Erro ao obter dados: {e}')