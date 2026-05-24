RISK_PROFILES = {
    "保守": {
        "label": "保守型",
        "desc": "追求稳健，厌恶波动，优先保本",
        "equity_ratio": 0.20,
        "bond_ratio": 0.60,
        "money_ratio": 0.20,
    },
    "稳健": {
        "label": "稳健型",
        "desc": "接受适度波动，追求长期增值",
        "equity_ratio": 0.50,
        "bond_ratio": 0.35,
        "money_ratio": 0.15,
    },
    "积极": {
        "label": "积极型",
        "desc": "可承受较大波动，追求高收益",
        "equity_ratio": 0.75,
        "bond_ratio": 0.15,
        "money_ratio": 0.10,
    },
}

RECOMMENDED_FUNDS = {
    "equity": [
        {"code": "110011", "name": "易方达中小盘混合", "style": "主动管理"},
        {"code": "163406", "name": "兴全合润混合", "style": "主动管理"},
        {"code": "510300", "name": "华泰柏瑞沪深300ETF", "style": "宽基指数"},
        {"code": "159915", "name": "易方达创业板ETF", "style": "成长指数"},
        {"code": "510500", "name": "南方中证500ETF", "style": "中盘指数"},
    ],
    "bond": [
        {"code": "110027", "name": "易方达纯债债券A", "style": "纯债"},
        {"code": "002611", "name": "博时信用债纯债A", "style": "纯债"},
        {"code": "000032", "name": "易方达信用债A", "style": "信用债"},
    ],
    "money": [
        {"code": "000198", "name": "天弘增利宝货币", "style": "货币基金"},
        {"code": "003003", "name": "华夏现金增利A", "style": "货币基金"},
    ],
}


def get_allocation(risk_level: str, total_amount: float):
    """根据风险偏好生成资产配置方案"""
    profile = RISK_PROFILES.get(risk_level, RISK_PROFILES["稳健"])

    equity_amount = total_amount * profile["equity_ratio"]
    bond_amount = total_amount * profile["bond_ratio"]
    money_amount = total_amount * profile["money_ratio"]

    equity_funds = RECOMMENDED_FUNDS["equity"]
    bond_funds = RECOMMENDED_FUNDS["bond"]
    money_funds = RECOMMENDED_FUNDS["money"]

    equity_per_fund = equity_amount / len(equity_funds) if equity_funds else 0
    bond_per_fund = bond_amount / len(bond_funds) if bond_funds else 0
    money_per_fund = money_amount / len(money_funds) if money_funds else 0

    allocation = {
        "profile": profile,
        "total_amount": total_amount,
        "breakdown": {
            "权益类": {
                "ratio": profile["equity_ratio"],
                "amount": equity_amount,
                "funds": [
                    {**f, "amount": round(equity_per_fund, 2)} for f in equity_funds
                ],
            },
            "债券类": {
                "ratio": profile["bond_ratio"],
                "amount": bond_amount,
                "funds": [
                    {**f, "amount": round(bond_per_fund, 2)} for f in bond_funds
                ],
            },
            "货币类": {
                "ratio": profile["money_ratio"],
                "amount": money_amount,
                "funds": [
                    {**f, "amount": round(money_per_fund, 2)} for f in money_funds
                ],
            },
        },
    }
    return allocation
