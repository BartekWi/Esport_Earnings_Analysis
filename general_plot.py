import streamlit as st
import plotly.express as px
from general_prep import metrics,get_grouped_data,funcs,groups
def get_chart(df,group,metric,func):
    df=get_grouped_data(df,group,metric,func)
    if group == "Genre":
        fig = px.bar(df, x=group, y=metric,
                     hover_name="Biggest: " + df['Game'].astype(str),
                     hover_data={metric: True, group: True},
                     title=metric,
                     )
    else:
        fig = px.line(df, x=group, y=metric,
                      markers=True,
                      hover_name="Biggest: " + df['Game'].astype(str),
                      hover_data={metric: True, group: True},
                      title=metric,
                      )
    if metric in ['TotalEarnings', 'OfflineEarnings']:
        fig.update_layout(yaxis_tickprefix='$', yaxis_tickformat=',')
    return fig
def chart(df):
    st.header("Grouped Metrics")
    with st.container(border=True):
        tabs = st.tabs(metrics)
        for i, met in enumerate(metrics):
            with tabs[i]:
                f_col, g_col = st.columns(2)
                with f_col:
                    func = st.radio("Function", funcs,key=f"func_radio_{met}_{i}")
                with g_col:
                    group = st.pills("Group by", groups, selection_mode='single', default='Genre', required=True,key=f"group_pills_{met}_{i}")

                chart = get_chart(df, group,met,func )
                st.plotly_chart(chart, width='stretch')