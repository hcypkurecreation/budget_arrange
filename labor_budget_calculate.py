# pyright: reportMissingTypeStubs=false
from typing import List, Dict

import pandas as pd  # type: ignore
import streamlit as st


def assign_near_equal_months(
    total_budget: int,
    p: int,
    q: int,
    r: int,
    wage_postdoc: int,
    wage_phd: int,
    wage_master: int,
    max_months: int,
    min_months: int,
) -> tuple[int, int, int, int]:
    """
    Given headcounts and budget, assign integer months (>=1) for postdoc/phd/master such that
    - spend <= total_budget
    - months are as close as possible (difference at most 1 when possible)

    Returns (tP, tD, tM, spend).
    If even 1 month each is unaffordable, returns (0,0,0, 0).
    """
    inc_p = p * wage_postdoc
    inc_q = q * wage_phd
    inc_r = r * wage_master

    unit_cost_sum = inc_p + inc_q + inc_r
    # Must at least afford min_months for all roles
    if unit_cost_sum * min_months > total_budget:
        return 0, 0, 0, 0

    # Start with baseline = min_months for all
    t_p = min_months
    t_q = min_months
    t_r = min_months
    spend = min_months * unit_cost_sum
    remaining = total_budget - spend

    # Greedily increment months keeping them as equal as possible
    while remaining >= min(inc_p, inc_q, inc_r):
        # Try to add one month to all three if possible
        if (
            t_p < max_months
            and t_q < max_months
            and t_r < max_months
            and remaining >= (inc_p + inc_q + inc_r)
        ):
            t_p += 1
            t_q += 1
            t_r += 1
            spend += inc_p + inc_q + inc_r
            remaining -= inc_p + inc_q + inc_r
            continue

        # Otherwise, increment only those at the current minimum month to keep spread <= 1
        current_min = min(t_p, t_q, t_r)
        progressed = False

        # Build candidates in order of cheaper increment cost
        candidates = sorted(
            [
                ("p", inc_p),
                ("q", inc_q),
                ("r", inc_r),
            ],
            key=lambda x: x[1],
        )
        for name, cost in candidates:
            if remaining < cost:
                continue
            if name == "p" and t_p == current_min and t_p < max_months:
                t_p += 1
                spend += cost
                remaining -= cost
                progressed = True
            elif name == "q" and t_q == current_min and t_q < max_months:
                t_q += 1
                spend += cost
                remaining -= cost
                progressed = True
            elif name == "r" and t_r == current_min and t_r < max_months:
                t_r += 1
                spend += cost
                remaining -= cost
                progressed = True

            if progressed:
                break

        if not progressed:
            break

    return t_p, t_q, t_r, spend


def find_feasible_solutions(
    total_budget: int,
    wage_postdoc: int,
    wage_phd: int,
    wage_master: int,
    consider_time: bool,
    max_months: int,
    min_months: int,
    max_solutions: int = 50000,
) -> List[Dict[str, int]]:
    """
    Find integer solutions (p, q, r) where:
      - p > q > r >= 1
      - p*wP + q*wD + r*wM <= total_budget

    Returns a list of dicts with counts and spend/leftover.
    """
    solutions: List[Dict[str, int]] = []

    # Early impossibility checks
    min_triple_cost = wage_postdoc + wage_phd + wage_master
    if total_budget < min_triple_cost:
        return []

    # Upper bounds for quick pruning
    max_r = max(1, total_budget // wage_master)

    for r in range(1, max_r + 1):
        # q must be at least r+1 (strictly greater than r)
        remaining_after_r = total_budget - r * wage_master
        if remaining_after_r <= 0:
            break

        # Max q limited by remaining budget and wage_phd
        max_q_given_r = remaining_after_r // wage_phd
        if max_q_given_r <= r:
            # Cannot pick any q strictly greater than r
            continue

        for q in range(r + 1, max_q_given_r + 1):
            remaining_after_q = remaining_after_r - q * wage_phd
            if remaining_after_q <= 0:
                break

            # Enforce q > p > r  => p <= q-1 and p >= r+1
            max_p_given_qr = remaining_after_q // wage_postdoc
            max_p_allowed = min(max_p_given_qr, q - 1)
            min_p_allowed = r + 1
            if max_p_allowed < min_p_allowed:
                continue

            for p in range(min_p_allowed, max_p_allowed + 1):
                base_spend = p * wage_postdoc + q * wage_phd + r * wage_master
                if base_spend <= total_budget:
                    if consider_time:
                        t_p, t_q, t_r, spend = assign_near_equal_months(
                            total_budget=total_budget,
                            p=p,
                            q=q,
                            r=r,
                            wage_postdoc=wage_postdoc,
                            wage_phd=wage_phd,
                            wage_master=wage_master,
                            max_months=max_months,
                            min_months=min_months,
                        )
                        if t_p == 0:
                            continue
                        leftover = total_budget - spend
                        if leftover == 0:
                            solutions.append(
                                {
                                    "postdoc": p,
                                    "phd": q,
                                    "master": r,
                                    "t_postdoc": t_p,
                                    "t_phd": t_q,
                                    "t_master": t_r,
                                    "spend": spend,
                                    "leftover": leftover,
                                    "headcount": p + q + r,
                                }
                            )
                    else:
                        leftover = total_budget - base_spend
                        if leftover == 0:
                            solutions.append(
                                {
                                    "postdoc": p,
                                    "phd": q,
                                    "master": r,
                                    "t_postdoc": 1,
                                    "t_phd": 1,
                                    "t_master": 1,
                                    "spend": base_spend,
                                    "leftover": leftover,
                                    "headcount": p + q + r,
                                }
                            )

                    if len(solutions) >= max_solutions:
                        return solutions
                else:
                    # Further increasing p only increases spend
                    break

    return solutions


def pick_best_solution(
    solutions: List[Dict[str, int]],
    objective: str,
) -> Dict[str, int]:
    if not solutions:
        return {}

    # For exact-budget solutions, prioritize by PhD count descending, then headcount, then postdocs
    return max(
        solutions,
        key=lambda s: (s["phd"], s["headcount"], s["postdoc"]) ,
    )


def main() -> None:
    st.set_page_config(page_title="劳务费预算排列", page_icon="💼", layout="centered")
    st.title("劳务费预算排列计算器")
    st.caption("满足 q(博士) > p(博士后) > r(硕士)，三者均 ≥ 1；仅保留预算恰好用尽(结余=0)的方案；工资可调整但需满足 博后工资>博士工资>硕士工资。")

    with st.sidebar:
        st.header("参数设置")
        total_budget = st.number_input("总劳务费预算(元)", min_value=1, step=1000, value=100000)

        st.subheader("工资设置(仅约束: 博后>博士>硕士)")
        wage_postdoc = st.number_input("博士后月工资", min_value=1, value=10000, step=100)
        wage_phd = st.number_input("博士月工资", min_value=1, value=4000, step=100)
        wage_master = st.number_input("硕士月工资", min_value=1, value=2000, step=100)

        objective = st.selectbox(
            "优化目标",
            [
                "最大化使用预算(最小结余)",
                "最大化人数",
                "最大化博士后数量",
            ],
        )

        consider_time = st.checkbox("考虑并分配工作时间(月)", value=True)
        min_months = st.slider("工作时间下限(月)", 1, 36, 15, 1)
        max_months = st.slider("工作时间上限(月)", min_months, 36, max(30, min_months), 1)

        max_solutions = st.slider("收集解的上限(影响计算时间)", 1000, 200000, 50000, 1000)

        st.caption("注意: 仅保留结余为0的方案；工资需满足 博后>博士>硕士。")

        st.divider()
        st.subheader("外聘人员设置")
        ext_wage = st.number_input("外聘人员月工资", min_value=0, value=0, step=100)
        ext_count = st.number_input("外聘人员人数", min_value=0, value=0, step=1)
        ext_months = st.slider("外聘人员工作时间(月)", 0, 60, 0, 1)

    if not (wage_postdoc > wage_phd > wage_master > 0):
        st.error("工资需满足: 博后 > 博士 > 硕士 > 0")
        return

    external_spend = int(ext_wage) * int(ext_count) * int(ext_months)
    if external_spend > total_budget:
        st.error("外聘人员费用已超过总预算，请调整外聘设置。")
        return
    remaining_budget = total_budget - external_spend

    # Compute
    with st.spinner("正在计算可行解..."):
        solutions = find_feasible_solutions(
            total_budget=remaining_budget,
            wage_postdoc=int(wage_postdoc),
            wage_phd=int(wage_phd),
            wage_master=int(wage_master),
            consider_time=consider_time,
            max_months=int(max_months),
            min_months=int(min_months),
            max_solutions=int(max_solutions),
        )

    if not solutions:
        st.warning("没有找到满足条件的方案。请调整预算或工资。")
        return

    best = pick_best_solution(solutions, objective)

    st.subheader("推荐方案(内部结余=0)")
    cols = st.columns(3)
    cols[0].metric("博士后人数 p", best.get("postdoc", 0))
    cols[1].metric("博士人数 q", best.get("phd", 0))
    cols[2].metric("硕士人数 r", best.get("master", 0))

    st.metric("内部总人数", best.get("headcount", 0))
    st.metric("外聘支出(元)", external_spend)
    st.metric("内部支出(元)", best.get("spend", 0))
    st.metric("总支出(元)", external_spend + best.get("spend", 0))
    st.metric("总预算结余(元)", total_budget - external_spend - best.get("spend", 0))

    if best.get("t_postdoc"):
        st.caption(
            f"自动分配的工作时间(月): 博后 {best['t_postdoc']} / 博士 {best['t_phd']} / 硕士 {best['t_master']}"
        )

    with st.expander("查看全部可行解"):
        df = pd.DataFrame(solutions).sort_values(
            by=["phd", "headcount", "postdoc"], ascending=[False, False, False]
        )
        st.dataframe(df, width="stretch", height=400)

        csv = df.to_csv(index=False).encode("utf-8-sig")
        st.download_button(
            label="下载所有方案 CSV",
            data=csv,
            file_name="labor_arrangements_internal_only.csv",
            mime="text/csv",
        )


if __name__ == "__main__":
    main()


