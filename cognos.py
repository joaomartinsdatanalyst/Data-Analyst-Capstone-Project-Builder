import pandas as pd


lista_variables = ['LanguageHaveWorkedWith','DatabaseHaveWorkedWith','PlatformHaveWorkedWith','WebframeHaveWorkedWith','LanguageWantToWorkWith','DatabaseWantToWorkWith','PlatformWantToWorkWith','WebframeWantToWorkWith']

df = pd.read_csv("survey_data_updated 5.csv")

for col in lista_variables:
    df_2 = (

        df[[col]]
        .dropna()
        .assign(**{
            col: lambda x: x[col].str.split(';')
        })
        .explode(col)
    )

    df_2[col] = df_2[col].str.strip()

    df_count = (
        df_2[col]
        .value_counts()
        .reset_index()
    )

    df_count.columns = [col, 'count']

    df_count = df_count.sort_values(by='count', ascending=False)
    df_count.to_csv(col+'.csv')