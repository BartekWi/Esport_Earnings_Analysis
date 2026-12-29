import streamlit as st
import plotly.graph_objs as go
import pandas as pd
from time_series_prep import grain_dict,get_metric_time_series
metric_names=['Earnings','Players','Tournaments']
def get_time_series_chart(df,metric,grain):
    data=get_metric_time_series(df,metric,grain)
    fig=go.Figure()
    fig.add_trace(go.Scatter(x=data['Date'],y=data[metric]))
    fig.update_layout(
        title=f'{metric}',
        xaxis_title=grain,
        yaxis_title=metric)
    return fig
def time_series_chart(df):
    st.header("Metrics over time")
    with st.container(border=True):

        grain=st.select_slider('Grain',grain_dict.keys())
        chart_tabs=st.tabs(metric_names)
        for i,met in enumerate(metric_names):
            with chart_tabs[i]:
                chart=get_time_series_chart(df,met,grain)
                st.plotly_chart(chart,width='stretch')