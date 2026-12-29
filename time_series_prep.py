import pandas as pd

grain_dict = {
    'Month': 'MS',
    'Bi-Monthly': '2MS',
    'Quarter': 'QS',
    'Half-Year': '6MS',
    'Year': 'YS'
}
def get_metric_time_series(df,metric,grain):
    return df.groupby(pd.Grouper(key='Date',freq=grain_dict[grain]))[metric].sum().reset_index()