import streamlit as st
import plotly.graph_objects as go
import pandas as pd
import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
from utils.allocation import get_allocation, RISK_PROFILES

st.set_page_config(page_title="资产配置", page_icon="🥧", layout="wide")
st.title("资产配置建议")

col1, col2 = st.columns(2)
with col1:
    total_amount = st.number_input(
        "投资总金额（元）",
        min_value=1000,
        max_value=10000000,
        value=100000,
        step=10000,
    )
with col2:
    risk_level = st.radio(
        "风险偏好",
        list(RISK_PROFILES.keys()),
        index=1,
        horizontal=True,
    )

profile = RISK_PROFILES[risk_level]
st.info(f"**{profile['label']}**：{profile['desc']}")

st.divider()

allocation = get_allocation(risk_level, total_amount)

col_chart, col_detail = st.columns([1, 2])

with col_chart:
    labels = list(allocation["breakdown"].keys())
    values = [v["ratio"] * 100 for v in allocation["breakdown"].values()]
    amounts = [v["amount"] for v in allocation["breakdown"].values()]

    fig = go.Figure(data=[go.Pie(
        labels=labels,
        values=values,
        hole=0.4,
        textinfo="label+percent",
        hovertemplate="%{label}: %{value:.0f}%<br>金额: ¥%{customdata:,.0f}<extra></extra>",
        customdata=amounts,
    )])
    fig.update_layout(title="配置比例", height=350, showlegend=False)
    st.plotly_chart(fig, use_container_width=True)

with col_detail:
    for category, info in allocation["breakdown"].items():
        st.subheader(f"{category}（{info['ratio']*100:.0f}% / ¥{info['amount']:,.0f}）")
        fund_rows = []
        for f in info["funds"]:
            fund_rows.append({
                "基金代码": f["code"],
                "基金名称": f["name"],
                "风格": f["style"],
                "建议金额(元)": f"¥{f['amount']:,.0f}",
            })
        st.dataframe(pd.DataFrame(fund_rows), use_container_width=True, hide_index=True)

st.divider()
st.caption("以上配置仅为参考建议，实际投资请结合个人情况和市场环境综合判断。")
