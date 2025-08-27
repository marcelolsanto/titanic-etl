import pandas as pd
from src.transform import transformar_dados


def test_transformar_dados_basic():
    # DataFrame mínimo com colunas necessárias
    df = pd.DataFrame({
        'PassengerId': [1, 2],
        'Name': ['A', 'B'],
        'Ticket': ['X', 'Y'],
        'Cabin': [None, None],
        'Age': [22, None],
        'Sex': ['male', 'female'],
        'Embarked': ['S', None],
    })

    result = transformar_dados(df)

    # Colunas esperadas: Age, Sex_* e Embarked_* (dependendo do get_dummies)
    assert 'Age' in result.columns
    assert 'Sex_male' in result.columns or 'Sex_female' in result.columns
    # Tabela não deve conter colunas removidas
    assert 'Cabin' not in result.columns
    assert 'Name' not in result.columns
    assert 'Ticket' not in result.columns
