# src/transform.py
import pandas as pd
# src/transform.py
import pandas as pd

def transformar_dados(df: pd.DataFrame) -> pd.DataFrame:
    """
    Função para transformar os dados do Titanic.
    """
    print("Iniciando a transformação dos dados...")
    
    # Trabalhar sobre uma cópia explícita para evitar atribuição encadeada
    df = df.copy()

    # Preencher a idade com a mediana (atribuição explícita evita chained assignment)
    median_age = df['Age'].median()
    df['Age'] = df['Age'].fillna(median_age)

    # Preencher o porto de embarque com a moda
    mode_embarked = df['Embarked'].mode()[0]
    df['Embarked'] = df['Embarked'].fillna(mode_embarked)

    # Remover a coluna 'Cabin' e outras desnecessárias (retornando novo DF)
    df = df.drop(['Cabin', 'PassengerId', 'Name', 'Ticket'], axis=1)

    # Converter variáveis categóricas em numéricas
    df = pd.get_dummies(df, columns=['Sex', 'Embarked'], drop_first=True)
    
    print("Transformação de dados concluída.")
    return df