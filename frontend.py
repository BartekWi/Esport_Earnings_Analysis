import streamlit as st
import pandas as pd
from data_loader import get_historical_data,get_general_data,descriptions_gen,descriptions_hist
from time_series_chart import time_series_chart
from pie_chart import pie_chart
from general_plot import chart
st.set_page_config(layout="wide")
with st.sidebar:
    st.header("Options")
    view=st.radio('Dataset',['General Data', 'Historical Data'])
if view=='General Data':
    st.title("General Esport Dataset")
    df_gen = get_general_data()
    config = {
        col: st.column_config.Column(help=desc)
        for col, desc in descriptions_gen.items()
    }
    st.dataframe(df_gen, column_config=config, hide_index=True)
    chart(df_gen)
    pie_chart(df_gen)
elif view=='Historical Data':
    st.title("Historical Esport Dataset")
    df_hist = get_historical_data()
    config = {
        col: st.column_config.Column(help=desc)
        for col, desc in descriptions_hist.items()
    }
    st.dataframe(df_hist, column_config=config, hide_index=True,width='stretch')
    time_series_chart(df_hist)
