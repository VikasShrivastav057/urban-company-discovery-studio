"""Pure, testable display helpers. No network requests or AI classification."""
import math
import pandas as pd
import plotly.graph_objects as go

REPEAT_LABELS=['Actual repeat','Will repeat','Will not repeat','Unknown']

def count_chart(series,color='#6941C6'):
    """Render counts as native integers with visible labels and stable hover."""
    values=[int(v) for v in series.tolist()]
    labels=[str(x) for x in series.index]
    high=max(values,default=0)
    step=max(1,math.ceil(high/5))
    fig=go.Figure(go.Bar(x=values,y=labels,orientation='h',marker_color=color,
        text=[str(v) for v in values],textposition='outside',cliponaxis=False,
        hovertemplate='<b>%{y}</b><br>Classified reviews: %{x:d}<extra></extra>',
        selected=dict(marker=dict(opacity=1)),unselected=dict(marker=dict(opacity=1))))
    fig.update_layout(height=max(230,42*len(labels)+85),margin=dict(l=12,r=50,t=16,b=50),
        paper_bgcolor='#FFFFFF',plot_bgcolor='#FFFFFF',font=dict(color='#302842',size=13),
        hoverlabel=dict(bgcolor='#FFFFFF',bordercolor='#6941C6',font=dict(color='#191625',size=14)),
        clickmode='event+select',dragmode=False,showlegend=False)
    fig.update_xaxes(range=[0,max(1,high*1.22)],tickmode='linear',tick0=0,dtick=step,tickformat='d',
        title='Number of classified reviews',gridcolor='#EEEAF4',fixedrange=True,zeroline=False)
    fig.update_yaxes(autorange='reversed',automargin=True,fixedrange=True)
    return fig

def repeat_summary(labels):
    values=labels['repeat'].fillna('Unknown')
    values=values.where(values.isin(REPEAT_LABELS),'Unknown')
    return values.value_counts().reindex(REPEAT_LABELS,fill_value=0).astype(int)

def matching_repeat_ids(labels,choice):
    if choice=='All analysed': return labels['Review_ID'].tolist()
    values=labels['repeat'].fillna('Unknown')
    values=values.where(values.isin(REPEAT_LABELS),'Unknown')
    return labels.loc[values.eq(choice),'Review_ID'].tolist()
