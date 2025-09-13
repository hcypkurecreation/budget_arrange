from typing import List

import pandas as pd  # type: ignore
import streamlit as st
from typing import List


def distribute_experts_evenly(total_experts: int) -> List[int]:
    """
    Distribute total_experts as evenly as possible across 4 meetings.
    Returns a list of 4 integers representing expert count per meeting.
    """
    if total_experts <= 0:
        return [0, 0, 0, 0]
    
    base_count = total_experts // 4
    remainder = total_experts % 4
    
    # Start with base count for all meetings
    distribution = [base_count] * 4
    
    # Distribute remainder to first few meetings
    for i in range(remainder):
        distribution[i] += 1
    
    return distribution


def main() -> None:
    st.set_page_config(page_title="专家费计算", page_icon="👥", layout="centered")
    st.title("专家费预算分配计算器")
    st.caption("根据总预算和每位专家费用，计算可邀请专家数量并平均分配到四场会议中。")

    with st.sidebar:
        st.header("参数设置")
        total_budget = st.number_input("专家费总预算(元)", min_value=1, step=1000, value=100000)
        expert_fee = st.number_input("每位专家费用(元)", min_value=1, step=100, value=5000)
        
        st.caption("四场会议：方案总体论证会、开题、中期检查、验收")

    # Calculate maximum number of experts
    max_experts = total_budget // expert_fee
    if max_experts == 0:
        st.error("预算不足邀请任何专家，请增加预算或降低专家费用。")
        return

    # Distribute experts across 4 meetings
    expert_distribution = distribute_experts_evenly(max_experts)
    
    meeting_names = ["方案总体论证会", "开题", "中期检查", "验收"]
    
    # Create results table
    results = []
    total_cost = 0
    
    for i, (meeting_name, expert_count) in enumerate(zip(meeting_names, expert_distribution)):
        meeting_cost = expert_count * expert_fee
        total_cost += meeting_cost
        results.append({
            "会议名称": meeting_name,
            "专家人数": expert_count,
            "会议费用(元)": meeting_cost
        })
    
    # Add total row
    results.append({
        "会议名称": "总计",
        "专家人数": max_experts,
        "会议费用(元)": total_cost
    })

    st.subheader("专家分配方案")
    
    # Display summary metrics
    col1, col2, col3 = st.columns(3)
    col1.metric("可邀请专家总数", max_experts)
    col2.metric("每位专家费用", f"{expert_fee:,}元")
    col3.metric("总预算使用", f"{total_cost:,}元")
    
    # Display table
    df = pd.DataFrame(results)
    st.dataframe(df, width="stretch", height=300)
    
    # Show distribution details
    st.subheader("分配详情")
    for i, (meeting_name, expert_count) in enumerate(zip(meeting_names, expert_distribution)):
        st.write(f"**{meeting_name}**: {expert_count}位专家 ({expert_count * expert_fee:,}元)")
    
    budget_remaining = total_budget - total_cost
    if budget_remaining > 0:
        st.info(f"预算结余: {budget_remaining:,}元")
    elif budget_remaining < 0:
        st.warning(f"预算超支: {-budget_remaining:,}元")

    # CSV download
    csv_data = df.to_csv(index=False).encode("utf-8-sig")
    st.download_button(
        label="下载分配方案 CSV",
        data=csv_data,
        file_name="expert_fee_distribution.csv",
        mime="text/csv",
    )


if __name__ == "__main__":
    main()
