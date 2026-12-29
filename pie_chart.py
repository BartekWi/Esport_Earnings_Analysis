import streamlit as st
import plotly.express as px
from general_prep import metrics,get_data_quantile
def get_pie_chart(df,metric,quant):
    df=get_data_quantile(df,metric,quant)
    fig=px.sunburst(df,values=metric,path=['Genre','Game'],
                    width=1000,height=1000,title="Prize values")
    if metric in ['TotalEarnings','OfflineEarnings']:
        fig.update_traces(
            hovertemplate="<b>%{label}</b><br>Earnings: %{value:.3~s} $<extra></extra>"
        )
    else:
        fig.update_traces(
            hovertemplate="<b>%{label}</b><br>Amount: %{value:.3~s}<extra></extra>"
        )
    return fig
def pie_chart(df):
    st.header("Metrics pie chart")
    with st.container(border=True):

        quant=st.slider(label='Data percentile',min_value=0,max_value=99)
        tabs=st.tabs(metrics)
        for i,met in enumerate(metrics):
            with tabs[i]:
                chart=get_pie_chart(df,met,quant)
                st.plotly_chart(chart,width='content')
