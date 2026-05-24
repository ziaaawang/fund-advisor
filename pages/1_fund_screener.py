import streamlit as st
import pandas as pd
import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
from utils.data_fetcher import get_fund_ranking, get_etf_list, get_lof_list

st.set_page_config(page_title="基金筛选", page_icon="🔍", layout="wide")
st.title("基金筛选")

tab1, tab2, tab3 = st.tabs(["公募基金排行", "ETF 实时", "LOF 实时"])

with tab1:
    search_kw = st.text_input(
        "搜索基金（代码或简称）", placeholder="输入基金代码或名称关键词", key="search_open"
    )
    col1, col2, col3 = st.columns([1, 1, 1])
    with col1:
        fund_type = st.selectbox(
            "基金类型",
            ["全部", "股票型", "混合型", "债券型", "指数型", "QDII"],
        )
    with col2:
        top_n = st.slider("显示数量", 10, 100, 30, step=10)
    with col3:
        sort_col = st.selectbox(
            "排序依据",
            ["近1年收益率", "近6月收益率", "近3月收益率", "近1月收益率"],
        )

    with st.spinner("正在加载基金排行数据..."):
        try:
            df = get_fund_ranking(fund_type)

            if search_kw.strip():
                kw = search_kw.strip()
                code_col = [c for c in df.columns if "代码" in c]
                name_col = [c for c in df.columns if "简称" in c or "名称" in c]
                mask = pd.Series(False, index=df.index)
                if code_col:
                    mask = mask | df[code_col[0]].astype(str).str.contains(kw, na=False)
                if name_col:
                    mask = mask | df[name_col[0]].astype(str).str.contains(kw, na=False, case=False)
                df = df[mask]

            sort_map = {
                "近1年收益率": "近1年",
                "近6月收益率": "近6月",
                "近3月收益率": "近3月",
                "近1月收益率": "近1月",
            }
            target_col = sort_map[sort_col]
            matching = [c for c in df.columns if target_col in c]
            if matching:
                col_name = matching[0]
                df[col_name] = pd.to_numeric(df[col_name], errors="coerce")
                df_sorted = df.dropna(subset=[col_name]).sort_values(
                    col_name, ascending=False
                ).head(top_n)
            else:
                df_sorted = df.head(top_n)

            display_cols = [c for c in df_sorted.columns if any(
                k in c for k in ["基金代码", "基金简称", "净值", "近1月", "近3月", "近6月", "近1年", "手续费"]
            )]
            if display_cols:
                st.dataframe(df_sorted[display_cols], use_container_width=True, hide_index=True)
            else:
                st.dataframe(df_sorted, use_container_width=True, hide_index=True)
        except Exception as e:
            st.error(f"加载失败: {e}")

with tab2:
    search_etf = st.text_input(
        "搜索ETF（代码或简称）", placeholder="输入ETF代码或名称关键词", key="search_etf"
    )
    with st.spinner("正在加载 ETF 数据..."):
        try:
            etf_df = get_etf_list()
            if search_etf.strip():
                kw = search_etf.strip()
                mask = pd.Series(False, index=etf_df.index)
                for c in etf_df.columns:
                    if any(k in c for k in ["代码", "简称", "名称"]):
                        mask = mask | etf_df[c].astype(str).str.contains(kw, na=False, case=False)
                etf_df = etf_df[mask]
            st.dataframe(etf_df.head(50), use_container_width=True, hide_index=True)
        except Exception as e:
            st.error(f"加载 ETF 数据失败: {e}")

with tab3:
    search_lof = st.text_input(
        "搜索LOF（代码或简称）", placeholder="输入LOF代码或名称关键词", key="search_lof"
    )
    with st.spinner("正在加载 LOF 数据..."):
        try:
            lof_df = get_lof_list()
            if search_lof.strip():
                kw = search_lof.strip()
                mask = pd.Series(False, index=lof_df.index)
                for c in lof_df.columns:
                    if any(k in c for k in ["代码", "简称", "名称"]):
                        mask = mask | lof_df[c].astype(str).str.contains(kw, na=False, case=False)
                lof_df = lof_df[mask]
            st.dataframe(lof_df.head(50), use_container_width=True, hide_index=True)
        except Exception as e:
            st.error(f"加载 LOF 数据失败: {e}")
