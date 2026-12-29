import streamlit as st
metrics=['TotalEarnings','OfflineEarnings','TotalPlayers','TotalTournaments']
funcs=['max','sum','mean']
groups=['Genre','ReleaseDate']
def get_data_quantile(df,metric,quant):
    mask = df[metric] > df[metric].quantile(quant / 100)
    return df[mask]
def get_grouped_data(df,group_name,metric,func):
    group=df.groupby(group_name)[metric]
    idx=group.idxmax()
    if func=='sum':
        df_grouped= group.sum()
    elif func=='max':
        df_grouped= group.max()
    elif func=='mean':
        df_grouped= group.mean()
    df_grouped=df_grouped.reset_index()
    df_grouped['Game']=df.loc[idx,"Game"].reset_index(drop=True)

    return df_grouped
