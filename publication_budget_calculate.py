from typing import List, Tuple

import math
import pandas as pd  # type: ignore
import streamlit as st
from typing import List, Tuple, Dict


def enumerate_solutions(
    total_price: float,
    unit_min: float,
    unit_max: float,
    max_pages: int,
    max_copies: int,
) -> List[dict]:
    """
    Find integer (x pages, y copies) and unit price u such that:
      - unit_min <= u <= unit_max
      - x, y are positive integers
      - total_price == x * y * u

    We discretize unit price to cents to ensure exact equality in currency arithmetic.
    """
    if total_price <= 0 or unit_min <= 0 or unit_max <= 0 or unit_min > unit_max:
        return []

    # Work in cents to avoid float issues
    total_cents = int(round(total_price * 100))
    min_cents = int(round(unit_min * 100))
    max_cents = int(round(unit_max * 100))

    solutions: List[dict] = []

    for u_cents in range(min_cents, max_cents + 1):
        # For a fixed unit price u, we need integers x,y such that x*y = total_cents / u_cents
        if total_cents % u_cents != 0:
            continue
        product_xy = total_cents // u_cents
        # Enumerate factor pairs of product_xy
        limit = int(math.isqrt(product_xy))
        for a in range(1, limit + 1):
            if product_xy % a != 0:
                continue
            b = product_xy // a
            # Consider both (x=a,y=b) and (x=b,y=a)
            candidates: List[Tuple[int, int]] = [(a, b)]
            if a != b:
                candidates.append((b, a))
            for x, y in candidates:
                if x <= 0 or y <= 0:
                    continue
                if x > max_pages or y > max_copies:
                    continue
                solutions.append(
                    {
                        "每本页数 x": x,
                        "册数 y": y,
                        "单价(元/页)": round(u_cents / 100.0, 2),
                        "总价(元)": round(total_cents / 100.0, 2),
                    }
                )

    # Deduplicate in case of overlaps
    unique = {
        (s["每本页数 x"], s["册数 y"], s["单价(元/页)"]): s
        for s in solutions
    }
    return list(unique.values())


def main() -> None:
    st.set_page_config(page_title="出版费计算", page_icon="📄", layout="centered")
    st.title("出版费预算反推计算器")
    st.caption("在单价区间内，枚举满足 总价 = x(页数) * y(册数) * 单价 的整数解。")

    with st.sidebar:
        st.header("参数设置")
        total_price = st.number_input("目标总价(元)", min_value=0.01, value=10000.00, step=100.0, format="%.2f")
        unit_min = st.number_input("单价下限(元/页)", min_value=0.01, value=0.5, step=0.01, format="%.2f")
        unit_max = st.number_input("单价上限(元/页)", min_value=0.01, value=1.5, step=0.01, format="%.2f")
        max_pages = st.slider("每本最多页数上限 x", 50, 1000, 1000, 1)
        max_copies = st.slider("最多册数上限 y", 1, 1000, 1000, 1)
        st.caption("为保证精确相等，按分为单位计算；x、y 为整数。")

    if unit_min > unit_max:
        st.error("单价下限不能大于上限")
        return

    with st.spinner("正在计算可行解..."):
        rows = enumerate_solutions(
            total_price=float(total_price),
            unit_min=float(unit_min),
            unit_max=float(unit_max),
            max_pages=int(max_pages),
            max_copies=int(max_copies),
        )

    st.subheader("可行解")
    if not rows:
        st.warning("未找到可行解，请调整参数范围。")
        return

    df = pd.DataFrame(rows).sort_values(by=["总价(元)", "单价(元/页)", "每本页数 x"], ascending=[False, True, True])
    st.dataframe(df, width="stretch", height=400)

    st.download_button(
        label="下载可行解 CSV",
        data=df.to_csv(index=False).encode("utf-8-sig"),
        file_name="publication_budget_solutions.csv",
        mime="text/csv",
    )


if __name__ == "__main__":
    main()


