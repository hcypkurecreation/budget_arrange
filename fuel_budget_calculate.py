from typing import List

import pandas as pd  # type: ignore
import streamlit as st
from typing import List


def compute_power_per_server(
    annual_budget: float, price_per_kwh: float, server_count: int
) -> float:
    """
    Given annual fuel budget (currency), electricity price per kWh, and number of servers x,
    with each server running 24h/day and 365 days/year, compute power y (kW) per server such that
    annual consumption cost equals the annual budget.

    Annual kWh = x * y(kW) * 24 * 365
    Annual cost = Annual kWh * price_per_kwh
    Solve for y.
    """
    if price_per_kwh <= 0 or server_count <= 0:
        return 0.0
    kwh_per_year_factor = server_count * 24 * 365
    y = annual_budget / (price_per_kwh * kwh_per_year_factor)
    return round(y, 2)


def main() -> None:
    st.set_page_config(page_title="燃料/电费预算计算", page_icon="⚡", layout="centered")
    st.title("年度电费反推服务器功耗计算器")
    st.caption("每台服务器24小时运行；根据年度电费预算与电价，计算每台功耗 y (kW)。")

    with st.sidebar:
        st.header("参数设置")
        price = st.number_input("电价(元/度)", min_value=0.0001, value=0.8, step=0.01, format="%.4f")
        annual_budget = st.number_input("年度燃料/电费预算(元)", min_value=0.0, value=100000.0, step=1000.0, format="%.2f")

        st.subheader("服务器数量范围")
        min_x = st.slider("最少服务器台数", 1, 15, 10, 1)
        max_x = st.slider("最多服务器台数", min_x, 30, max(100, min_x), 1)

        st.caption("公式: 年度费用 = x * y(kW) * 24 * 365 * 电价；结果 y 四舍五入到小数点后2位。")

    # Generate results for the range [min_x, max_x]
    rows: List[dict] = []
    for x in range(min_x, max_x + 1):
        y = compute_power_per_server(annual_budget=float(annual_budget), price_per_kwh=float(price), server_count=int(x))
        daily_kwh_per_server = round(y * 24, 2)
        annual_kwh_per_server = round(y * 24 * 365, 2)
        # Totals across x servers
        daily_kwh_total = round(daily_kwh_per_server * x, 2)
        annual_kwh_total = round(annual_kwh_per_server * x, 2)
        daily_cost_total = round(daily_kwh_total * float(price), 2)
        annual_cost_total = round(annual_kwh_total * float(price), 2)
        rows.append({
            "服务器数量": x,
            "每台服务器每小时功耗（千瓦）": y,
            "每台服务器每日功耗（千瓦时）": daily_kwh_per_server,
            "每台服务器每年功耗（千瓦时）": annual_kwh_per_server,
            "每日总功耗（千瓦时）": daily_kwh_total,
            "每年总功耗（千瓦时）": annual_kwh_total,
            "每日总费用（元）": daily_cost_total,
            "每年总费用（元）": annual_cost_total,
        })

    st.subheader("结果")
    if not rows:
        st.info("请调整服务器数量范围。")
        return

    df = pd.DataFrame(rows)
    st.dataframe(df, width="stretch", height=400)

    st.download_button(
        label="下载结果 CSV",
        data=df.to_csv(index=False).encode("utf-8-sig"),
        file_name="fuel_budget_power_per_server.csv",
        mime="text/csv",
    )


if __name__ == "__main__":
    main()


