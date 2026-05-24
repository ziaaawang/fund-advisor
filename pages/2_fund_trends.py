import streamlit as st
import plotly.graph_objects as go
import pandas as pd
import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
from utils.data_fetcher import get_fund_nav_history, get_etf_nav_history, calc_metrics

st.set_page_config(page_title="走势查看", page_icon="📈", layout="wide")
st.title("基金走势查看")

col1, col2 = st.columns([2, 1])
with col1:
    fund_codes_input = st.text_input(
        "输入基金代码（多个用逗号分隔）",
        value="110011,510300",
        help="示例：110011（易方达中小盘）, 510300（沪深300ETF）",
    )
with col2:
    period = st.selectbox("时间范围", ["近1年", "近6月", "近3月", "近1月"], index=0)

period_days = {"近1年": 365, "近6月": 180, "近3月": 90, "近1月": 30}
days = period_days[period]

fund_codes = [c.strip() for c in fund_codes_input.split(",") if c.strip()]

if fund_codes:
    fig = go.Figure()
    metrics_data = []

    for code in fund_codes:
        with st.spinner(f"正在获取 {code} 数据..."):
            df = get_fund_nav_history(code, days=days)
            if df.empty:
                df = get_etf_nav_history(code, days=days)
            if df.empty:
                st.warning(f"基金 {code} 数据获取失败，请检查代码是否正确")
                continue

            nav_normalized = df["nav"] / df["nav"].iloc[0] * 100
            fig.add_trace(go.Scatter(
                x=df["date"],
                y=nav_normalized,
                mode="lines",
                name=code,
            ))

            metrics = calc_metrics(df["nav"])
            metrics["基金代码"] = code
            metrics_data.append(metrics)

    if fig.data:
        fig.update_layout(
            title="净值走势对比（基准化=100）",
            xaxis_title="日期",
            yaxis_title="净值（基准=100）",
            hovermode="x unified",
            height=500,
        )
        st.plotly_chart(fig, use_container_width=True)

    if metrics_data:
        st.subheader("收益指标对比")
        metrics_df = pd.DataFrame(metrics_data)
        col_rename = {
            "基金代码": "基金代码",
            "total_return_pct": "区间收益率(%)",
            "max_drawdown_pct": "最大回撤(%)",
            "sharpe_ratio": "夏普比率",
            "annualized_vol_pct": "年化波动率(%)",
        }
        metrics_df = metrics_df.rename(columns=col_rename)
        display_order = [v for v in col_rename.values() if v in metrics_df.columns]
        st.dataframe(metrics_df[display_order], use_container_width=True, hide_index=True)
else:
    st.info("请输入基金代码查看走势")
