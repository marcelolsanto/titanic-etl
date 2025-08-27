# titanic-etl

ETL pipeline em Python para o dataset Titanic — coleta, transformação (pandas) e carga em SQLite.

## Visão geral
- `src/ingest.py`: coleta dados do arquivo CSV.
- `src/transform.py`: transforma os dados (preenche valores ausentes, remove colunas, codifica categóricas).
- `src/load.py`: carrega o DataFrame transformado em um banco SQLite (`database/titanic.db`).
- `src/main.py`: entrypoint que orquestra as etapas e configura logging.
- `data/train.csv`: arquivo de dados de entrada usado para desenvolvimento.
- `tests/`: testes unitários com `pytest`.

## Requisitos
- Python 3.8+ (recomendado usar um virtualenv local).
- Dependências listadas em `requirements.txt`.

## Como usar
1. Criar e ativar um ambiente virtual (Windows PowerShell):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Instalar dependências:

```powershell
.venv\Scripts\python.exe -m pip install -r requirements.txt
```

3. Rodar o pipeline:

```powershell
.venv\Scripts\python.exe src\main.py
```

## Logs
- O projeto usa o módulo `logging`. Por padrão, `src/main.py` configura o nível INFO e um formato básico. Para logs mais verbosos, altere o nível para DEBUG na função `configure_logging()`.

## Testes
- Para rodar os testes unitários:

```powershell
.venv\Scripts\python.exe -m pytest -q
```

## Dicas e boas práticas
- Não comite o ambiente virtual nem o arquivo de banco de dados (já listado em `.gitignore`).
- Para atualizar dependências reproduzíveis, gere `requirements.txt` com:

```powershell
.venv\Scripts\python.exe -m pip freeze > requirements.txt
```

## Sugestões futuras
- Configurar CI (GitHub Actions) para rodar `pytest` em cada PR.
- Adicionar testes de integração que verifiquem a carga no SQLite.
- Melhorar logging (handlers, rotação de arquivos) e adicionar validação de esquema dos dados.

---

Repositório recomendado: `titanic-etl` (nome curto, descritivo). Tópicos sugeridos: `python`, `etl`, `pandas`, `sqlite`, `data-pipeline`, `pytest`.
# Titanic data pipeline

Projeto simples de pipeline de ETL para os dados do Titanic.

Visão geral
- `src/ingest.py`: coleta dados do arquivo CSV.
- `src/transform.py`: transforma os dados (preenche valores ausentes, remove colunas, codifica categóricas).
- `src/load.py`: carrega o DataFrame transformado em um banco SQLite (`database/titanic.db`).
- `src/main.py`: entrypoint que orquestra as etapas.
- `data/train.csv`: arquivo de dados de entrada (não comitado em produção se necessário).
- `tests/`: testes unitários com `pytest`.

Requisitos
- Python 3.8+ (o projeto foi desenvolvido com um virtualenv local).
- Dependências listadas em `requirements.txt`.

Como usar
1. Criar e ativar um ambiente virtual (Windows PowerShell):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Instalar dependências:

```powershell
.venv\Scripts\python.exe -m pip install -r requirements.txt
```

3. Rodar o pipeline:

```powershell
.venv\Scripts\python.exe src\main.py
```

Logs
- O projeto usa o módulo `logging`. Por padrão, `src/main.py` configura o nível INFO e um formato básico.

Testes
- Para rodar os testes unitários:

```powershell
.venv\Scripts\python.exe -m pytest -q
```
# titanic-etl
