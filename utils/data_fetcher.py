import akshare as ak
import pandas as pd
from datetime import datetime, timedelta
import streamlit as st


@st.cache_data(ttl=3600)
def get_fund_ranking(fund_type="全部"):
    """获取开放式基金排行数据"""
    type_map = {
        "全部": "全部",
        "股票型": "股票型",
        "混合型": "混合型",
        "债券型": "债券型",
        "指数型": "指数型",
        "QDII": "QDII",
    }
    ft = type_map.get(fund_type, "全部")
    df = ak.fund_open_fund_rank_em(symbol=ft)
    df.columns = [c.strip() for c in df.columns]
    return df


@st.cache_data(ttl=3600)
def get_etf_list():
    """获取ETF基金列表"""
    df = ak.fund_etf_spot_em()
    return df


@st.cache_data(ttl=3600)
def get_lof_list():
    """获取LOF基金列表"""
    df = ak.fund_lof_spot_em()
    return df


@st.cache_data(ttl=1800)
def get_fund_nav_history(fund_code: str, days: int = 365):
    """获取基金历史净值"""
    end_date = datetime.now().strftime("%Y%m%d")
    start_date = (datetime.now() - timedelta(days=days)).strftime("%Y%m%d")
    try:
        df = ak.fund_open_fund_info_em(symbol=fund_code, indicator="单位净值走势")
        df.columns = ["date", "nav", "pct_change"]
        df["date"] = pd.to_datetime(df["date"])
        df = df[df["date"] >= pd.to_datetime(start_date)]
        df = df.sort_values("date").reset_index(drop=True)
        return df
    except Exception:
        return pd.DataFrame(columns=["date", "nav", "pct_change"])


@st.cache_data(ttl=1800)
def get_fund_info(fund_code: str):
    """获取基金基本信息"""
    try:
        df = ak.fund_individual_basic_info_xq(symbol=fund_code)
        return df
    except Exception:
        return None


@st.cache_data(ttl=3600)
def get_etf_nav_history(fund_code: str, days: int = 365):
    """获取ETF历史行情"""
    end_date = datetime.now().strftime("%Y%m%d")
    start_date = (datetime.now() - timedelta(days=days)).strftime("%Y%m%d")
    try:
        df = ak.fund_etf_hist_em(
            symbol=fund_code,
            period="daily",
            start_date=start_date,
            end_date=end_date,
            adjust="qfq",
        )
        df = df[["日期", "收盘"]].copy()
        df.columns = ["date", "nav"]
        df["date"] = pd.to_datetime(df["date"])
        df["pct_change"] = df["nav"].pct_change() * 100
        df = df.sort_values("date").reset_index(drop=True)
        return df
    except Exception:
        return pd.DataFrame(columns=["date", "nav", "pct_change"])


def calc_metrics(nav_series: pd.Series):
    """计算收益率指标"""
    if nav_series.empty or len(nav_series) < 2:
        return {}
    total_return = (nav_series.iloc[-1] / nav_series.iloc[0] - 1) * 100
    daily_returns = nav_series.pct_change().dropna()
    max_drawdown = ((nav_series / nav_series.cummax()) - 1).min() * 100
    sharpe = 0.0
    if daily_returns.std() > 0:
        sharpe = (daily_returns.mean() / daily_returns.std()) * (252 ** 0.5)
    annualized_vol = daily_returns.std() * (252 ** 0.5) * 100
    return {
        "total_return_pct": round(total_return, 2),
        "max_drawdown_pct": round(max_drawdown, 2),
        "sharpe_ratio": round(sharpe, 2),
        "annualized_vol_pct": round(annualized_vol, 2),
    }
