import streamlit as st

st.set_page_config(
    page_title="基金筛选与资产配置",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.title("基金筛选与资产配置看板")

st.markdown("""
### 功能导航

- **基金筛选** — 按类型和指标筛选优质公募基金/ETF/LOF
- **走势查看** — 查看基金历史净值走势，多基金对比
- **资产配置** — 输入资金和风险偏好，获得配置建议

👈 请从左侧导航栏选择功能页面
""")

st.divider()
st.caption("数据来源：东方财富（via akshare） | 仅供参考，不构成投资建议")
