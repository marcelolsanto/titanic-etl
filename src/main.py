# src/main.py
import logging

from ingest import coletar_dados
from transform import transformar_dados
from load import carregar_dados


def configure_logging():
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    )


if __name__ == "__main__":
    configure_logging()

    # Definir os caminhos e nomes
    caminho_dados_brutos = 'data/train.csv'
    caminho_banco_dados = 'database/titanic.db'
    nome_tabela_final = 'passageiros_processados'
    
    logging.getLogger(__name__).info("--- INICIANDO PIPELINE DE DADOS DO TITANIC ---")
    
    # Etapa 1: Coleta (Extract)
    dados_brutos = coletar_dados(caminho_dados_brutos)
    
    # Etapa 2: Transformação (Transform)
    dados_transformados = transformar_dados(dados_brutos)
    
    # Etapa 3: Carga (Load)
    carregar_dados(dados_transformados, caminho_banco_dados, nome_tabela_final)
    
    logging.getLogger(__name__).info("--- PIPELINE DE DADOS CONCLUÍDO COM SUCESSO ---")