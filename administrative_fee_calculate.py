from typing import List, Dict
import pandas as pd  # type: ignore
import streamlit as st
import numpy as np
from typing import List, Dict


# 主要省会城市、旅游热门城市、教育城市高铁票价参考（从北京出发，二等座，元，向上取整到百元）
MAJOR_CITIES_RAIL_PRICES = {
    # 直辖市和主要省会城市
    "北京": 0, "天津": 100, "石家庄": 200, "太原": 200, "呼和浩特": 300,
    "沈阳": 300, "长春": 400, "哈尔滨": 600, "上海": 600, "南京": 500,
    "杭州": 600, "合肥": 500, "福州": 800, "南昌": 700, "济南": 200,
    "郑州": 400, "武汉": 600, "长沙": 700, "广州": 900, "南宁": 900,
    "海口": 1100, "重庆": 800, "成都": 800, "贵阳": 800, "昆明": 1200,
    "拉萨": 2300, "西安": 600, "兰州": 700, "西宁": 700, "银川": 700, "乌鲁木齐": 1400,
    
    # 旅游热门城市
    "青岛": 300, "大连": 400, "厦门": 900, "三亚": 1200, "桂林": 900,
    "张家界": 700, "丽江": 1200, "大理": 1200, "九寨沟": 800, "黄山": 600,
    "泰山": 200, "庐山": 700, "华山": 600, "峨眉山": 800, "普陀山": 600,
    "五台山": 200, "武夷山": 800, "承德": 200, "秦皇岛": 300, "威海": 400,
    "烟台": 400, "洛阳": 400, "开封": 400, "苏州": 600, "无锡": 600,
    "扬州": 500, "镇江": 500, "常州": 600, "嘉兴": 600, "湖州": 600,
    "绍兴": 600, "温州": 800, "金华": 600, "台州": 700, "宁波": 600,
    "舟山": 600, "珠海": 900, "深圳": 900, "佛山": 900, "东莞": 900,
    "中山": 900, "江门": 900, "湛江": 1000, "汕头": 900, "韶关": 800,
    "肇庆": 900, "惠州": 900, "梅州": 800, "汕尾": 900, "河源": 800,
    "阳江": 900, "清远": 800, "潮州": 900, "揭阳": 900, "云浮": 900, "茂名": 900,
    
    # 教育条件良好的城市
    "保定": 200, "齐齐哈尔": 700, "大庆": 600, "佳木斯": 800, "牡丹江": 700,
    "徐州": 400, "芜湖": 500, "蚌埠": 500, "淮南": 500, "马鞍山": 500,
    "淮北": 500, "铜陵": 600, "安庆": 600, "滁州": 500, "阜阳": 500,
    "宿州": 500, "六安": 500, "亳州": 500, "池州": 600, "宣城": 600,
    "莆田": 800, "三明": 800, "泉州": 800, "漳州": 900, "南平": 800,
    "龙岩": 800, "宁德": 800, "景德镇": 700, "萍乡": 700, "九江": 700,
    "新余": 700, "鹰潭": 700, "赣州": 700, "吉安": 700, "宜春": 700,
    "抚州": 700, "上饶": 700, "淄博": 200, "枣庄": 300, "东营": 300,
    "潍坊": 300, "济宁": 300, "泰安": 200, "日照": 300, "临沂": 300,
    "德州": 200, "聊城": 300, "滨州": 300, "菏泽": 300, "平顶山": 400,
    "安阳": 400, "鹤壁": 400, "新乡": 400, "焦作": 400, "濮阳": 400,
    "许昌": 400, "漯河": 400, "三门峡": 500, "南阳": 500, "商丘": 400,
    "信阳": 500, "周口": 400, "驻马店": 500, "济源": 400, "黄石": 600,
    "十堰": 700, "宜昌": 600, "襄阳": 600, "鄂州": 600, "荆门": 600,
    "孝感": 600, "荆州": 600, "黄冈": 600, "咸宁": 600, "随州": 600,
    "株洲": 700, "湘潭": 700, "衡阳": 700, "邵阳": 800, "岳阳": 700,
    "常德": 700, "益阳": 700, "郴州": 700, "永州": 800, "怀化": 800,
    "娄底": 700, "湘西": 800, "柳州": 900, "梧州": 900, "北海": 1000,
    "防城港": 1000, "钦州": 1000, "贵港": 900, "玉林": 900, "百色": 1000,
    "贺州": 900, "河池": 1000, "来宾": 900, "崇左": 1000, "三沙": 1200,
    "儋州": 1100, "自贡": 800, "攀枝花": 1000, "泸州": 800, "德阳": 800,
    "绵阳": 800, "广元": 800, "遂宁": 800, "内江": 800, "乐山": 800,
    "南充": 800, "眉山": 800, "宜宾": 800, "广安": 800, "达州": 800,
    "雅安": 800, "巴中": 800, "资阳": 800, "六盘水": 900, "遵义": 800,
    "安顺": 800, "毕节": 900, "铜仁": 900, "黔西南": 900, "黔东南": 900,
    "黔南": 900, "曲靖": 1200, "玉溪": 1200, "保山": 1300, "昭通": 1200,
    "普洱": 1300, "临沧": 1300, "楚雄": 1200, "红河": 1300, "文山": 1300,
    "西双版纳": 1300, "德宏": 1300, "怒江": 1300, "迪庆": 1300,
    "日喀则": 2400, "昌都": 2400, "林芝": 2400, "山南": 2300, "那曲": 2400,
    "阿里": 2500, "铜川": 600, "宝鸡": 600, "咸阳": 600, "渭南": 600,
    "延安": 700, "汉中": 700, "榆林": 700, "安康": 700, "商洛": 700,
    "嘉峪关": 700, "金昌": 700, "白银": 700, "天水": 700, "武威": 700,
    "张掖": 800, "平凉": 700, "酒泉": 800, "庆阳": 700, "定西": 700,
    "陇南": 700, "临夏": 700, "甘南": 800, "海东": 700, "海北": 800,
    "黄南": 800, "海南": 800, "果洛": 800, "玉树": 800, "海西": 800,
    "石嘴山": 700, "吴忠": 700, "固原": 700, "中卫": 700, "克拉玛依": 1400,
    "吐鲁番": 1400, "哈密": 1400, "昌吉": 1400, "博尔塔拉": 1500,
    "巴音郭楞": 1500, "阿克苏": 1500, "克孜勒苏": 1500, "喀什": 1500,
    "和田": 1500, "伊犁": 1500, "塔城": 1500, "阿勒泰": 1500,
    "石河子": 1400, "阿拉尔": 1500, "图木舒克": 1500, "五家渠": 1400,
    "北屯": 1500, "铁门关": 1500, "双河": 1500, "可克达拉": 1500,
    "昆玉": 1500, "胡杨河": 1500, "新星": 1500,
}


def calculate_travel_cost_per_person(destination: str, days: int) -> int:
    """Calculate travel cost per person for a destination."""
    # Get rail price (default to 500 if not in our list)
    rail_price_one_way = MAJOR_CITIES_RAIL_PRICES.get(destination, 500)
    rail_cost_round_trip = rail_price_one_way * 2
    
    # Daily expenses as per regulations
    daily_accommodation = 420
    daily_meal_allowance = 100
    daily_transport = 80
    daily_total = daily_accommodation + daily_meal_allowance + daily_transport
    
    # Total cost per person
    return rail_cost_round_trip + (daily_total * days)


def optimize_travel_allocation(
    destinations: List[str], 
    travel_days: List[int], 
    total_budget: int,
    min_travelers: int = 1,
    max_travelers: int = 20,
    min_trips: int = 1,
    max_trips: int = 10,
    max_variance: float = 10.0
) -> List[Dict]:
    """
    Optimize travel allocation to maximize budget utilization while respecting 
    the maximum allowed variance in traveler × trip products across destinations.
    """
    if not destinations or total_budget <= 0:
        return []
    
    n_destinations = len(destinations)
    
    # Calculate cost per person for each destination
    costs_per_person = []
    for i, dest in enumerate(destinations):
        days = travel_days[i] if i < len(travel_days) else travel_days[0]
        cost = calculate_travel_cost_per_person(dest, days)
        costs_per_person.append(cost)
    
    # Try different allocation strategies
    best_allocation = None
    best_budget_utilization = 0.0
    best_variance = 999999.0
    
    # Strategy 1: Equal traveler × trip products (variance = 0)
    if max_variance >= 0.0:
        for base_travelers in range(min_travelers, max_travelers + 1):
            for base_trips in range(min_trips, max_trips + 1):
                # Calculate total cost for this base allocation
                total_cost = 0
                for i in range(n_destinations):
                    travelers = base_travelers
                    trips = base_trips
                    total_cost += travelers * trips * costs_per_person[i]
                
                if total_cost <= total_budget:
                    # Check if this is better
                    budget_utilization = total_cost / total_budget
                    variance = 0.0  # All products are equal
                    
                    if (budget_utilization > best_budget_utilization or 
                        (budget_utilization == best_budget_utilization and variance < best_variance)):
                        best_budget_utilization = budget_utilization
                        best_variance = variance
                        best_allocation = [(base_travelers, base_trips) for _ in range(n_destinations)]
    
    # Strategy 2: Flexible search within budget and variance constraints
    if best_allocation is None:
        # Generate all possible traveler-trip combinations for each destination
        # and find combinations that respect variance constraints
        
        # First, find the target product range based on budget
        # Calculate average cost per person across all destinations
        # avg_cost_per_person = sum(costs_per_person) / len(costs_per_person)
        
        # Generate all valid combinations for each destination
        valid_combinations = []
        for i in range(n_destinations):
            dest_combinations = []
            cost_per_person = costs_per_person[i]
            
            # Try different traveler-trip combinations
            for travelers in range(min_travelers, max_travelers + 1):
                for trips in range(min_trips, max_trips + 1):
                    product = travelers * trips
                    cost = product * cost_per_person
                    
                    # Only consider combinations that could fit in budget
                    if cost <= total_budget:
                        dest_combinations.append({
                            'travelers': travelers,
                            'trips': trips,
                            'product': product,
                            'cost': cost
                        })
            
            valid_combinations.append(dest_combinations)
        
        # Now try different combinations across destinations
        # Use a more systematic approach to explore the solution space
        max_attempts = 10000  # Limit to prevent infinite loops
        attempts = 0
        
        # Try random combinations that respect constraints
        import random
        random.seed(42)  # For reproducible results
        
        while attempts < max_attempts:
            attempts += 1
            
            # Randomly select one combination for each destination
            allocation = []
            products = []
            total_cost = 0
            
            for i in range(n_destinations):
                if valid_combinations[i]:  # Make sure there are valid combinations
                    combination = random.choice(valid_combinations[i])
                    allocation.append((combination['travelers'], combination['trips']))
                    products.append(combination['product'])
                    total_cost += combination['cost']
                else:
                    # No valid combinations for this destination
                    break
            
            # Check if this allocation is valid
            if len(allocation) == n_destinations and total_cost <= total_budget:
                if len(products) > 1:
                    variance = float(np.var(products))
                else:
                    variance = 0.0
                
                if variance <= max_variance:
                    budget_utilization = total_cost / total_budget
                    
                    if (budget_utilization > best_budget_utilization or 
                        (budget_utilization == best_budget_utilization and variance < best_variance)):
                        best_budget_utilization = budget_utilization
                        best_variance = variance
                        best_allocation = allocation
                        
                        # If we found a very good solution, we can stop early
                        if budget_utilization > 0.95:
                            break
    
    # Strategy 3: Advanced optimization with flexible product combinations
    if best_allocation is not None:
        # Try more sophisticated optimization strategies
        allocation = best_allocation.copy()
        
        # Calculate current total cost
        total_cost = sum(travelers * trips * costs_per_person[i] 
                        for i, (travelers, trips) in enumerate(allocation))
        
        # Strategy 3a: Try to find better combinations by exploring different product values
        max_iterations = 50
        for _ in range(max_iterations):
            if total_cost >= total_budget * 0.98:  # Stop if budget is very well utilized
                break
                
            current_products = [travelers * trips for travelers, trips in allocation]
            current_variance = float(np.var(current_products)) if len(current_products) > 1 else 0.0
            
            # Try to improve by finding better combinations
            improved = False
            
            # For each destination, try different traveler-trip combinations
            for i in range(n_destinations):
                current_travelers, current_trips = allocation[i]
                current_product = current_travelers * current_trips
                cost_per_person = costs_per_person[i]
                
                # Try different combinations that could improve budget utilization
                for new_travelers in range(min_travelers, max_travelers + 1):
                    for new_trips in range(min_trips, max_trips + 1):
                        new_product = new_travelers * new_trips
                        new_cost = new_product * cost_per_person
                        
                        # Calculate the cost difference
                        cost_diff = new_cost - (current_product * cost_per_person)
                        
                        # Only consider changes that increase budget utilization
                        if cost_diff > 0 and total_cost + cost_diff <= total_budget:
                            # Check if this change maintains variance constraint
                            new_allocation = allocation.copy()
                            new_allocation[i] = (new_travelers, new_trips)
                            new_products = [t * tr for t, tr in new_allocation]
                            new_variance = float(np.var(new_products)) if len(new_products) > 1 else 0.0
                            
                            if new_variance <= max_variance:
                                # This is a valid improvement
                                allocation[i] = (new_travelers, new_trips)
                                total_cost += cost_diff
                                improved = True
                                break
                    
                    if improved:
                        break
                
                if improved:
                    break
            
            if not improved:
                break  # No more improvements possible
        
        # Strategy 3b: Try swapping combinations between destinations
        # This can help balance products while maintaining budget constraints
        for _ in range(10):  # Limited iterations for swapping
            current_products = [travelers * trips for travelers, trips in allocation]
            current_variance = float(np.var(current_products)) if len(current_products) > 1 else 0.0
            
            # Try swapping combinations between destinations
            for i in range(n_destinations):
                for j in range(i + 1, n_destinations):
                    # Try swapping the allocations
                    temp_allocation = allocation.copy()
                    temp_allocation[i], temp_allocation[j] = temp_allocation[j], temp_allocation[i]
                    
                    # Check if this swap is beneficial
                    new_total_cost = sum(travelers * trips * costs_per_person[k] 
                                       for k, (travelers, trips) in enumerate(temp_allocation))
                    
                    if new_total_cost <= total_budget:
                        new_products = [t * tr for t, tr in temp_allocation]
                        new_variance = float(np.var(new_products)) if len(new_products) > 1 else 0.0
                        
                        # Accept swap if it improves variance without exceeding budget
                        if new_variance < current_variance:
                            allocation = temp_allocation
                            total_cost = new_total_cost
                            break
                else:
                    continue
                break
            else:
                break  # No more beneficial swaps
    
    # Create result
    result = []
    for i, (travelers, trips) in enumerate(allocation):
        if i < len(destinations):
            dest = destinations[i]
            days = travel_days[i] if i < len(travel_days) else travel_days[0]
            cost_per_person = calculate_travel_cost_per_person(dest, days)
            total_cost = travelers * trips * cost_per_person
            
            result.append({
                "destination": dest,
                "travelers": travelers,
                "trips": trips,
                "days": days,
                "cost_per_person": cost_per_person,
                "total_cost": total_cost,
                "product": travelers * trips
            })
    
    return result


def main() -> None:
    st.set_page_config(page_title="事务费计算器", page_icon="📋", layout="wide")
    st.title("事务费计算器")
    st.caption("计算会议费和差旅费，智能优化出差安排以最大化预算利用")

    # Sidebar for inputs
    with st.sidebar:
        st.header("参数设置")
        
        # Meeting budget
        total_meeting_budget = st.number_input("会议费总预算(元)", min_value=0, step=1000, value=50000)
        
        # Travel budget
        total_travel_budget = st.number_input("差旅费总预算(元)", min_value=0, step=1000, value=100000)
        
        # Travel parameters
        st.subheader("差旅优化设置")
        num_destinations = st.number_input("出差目的地数量", min_value=1, max_value=10, value=3)
        
        # Destination-specific settings
        st.subheader("目的地设置")
        destinations = []
        travel_days = []
        
        for i in range(num_destinations):
            st.write(f"**目的地 {i+1}**")
            dest = st.selectbox(
                f"城市 {i+1}",
                options=[""] + list(MAJOR_CITIES_RAIL_PRICES.keys()),
                key=f"dest_{i}"
            )
            if not dest:
                dest = st.text_input(f"或输入其他城市 {i+1}", key=f"custom_dest_{i}")
            
            days = st.number_input(f"出差天数 {i+1}", min_value=1, max_value=30, value=3, key=f"days_{i}")
            
            if dest:
                destinations.append(dest)
                travel_days.append(days)
        
        # Optimization constraints
        st.subheader("优化约束")
        min_travelers = st.number_input("最少出差人数", min_value=1, value=1)
        max_travelers = st.number_input("最多出差人数", min_value=min_travelers, value=10)
        min_trips = st.number_input("最少出差次数", min_value=1, value=1)
        max_trips = st.number_input("最多出差次数", min_value=min_trips, value=5)
        
        # Variance constraint for travelers × trips product
        st.subheader("均衡性设置")
        max_variance = st.slider(
            "允许的人数×次数差距(方差)", 
            min_value=0.0, 
            max_value=100.0, 
            value=10.0, 
            step=0.5,
            help="控制不同目的地之间人数×次数乘积的差异程度，0表示完全相等，数值越大允许差异越大"
        )
        

    # Meeting Fee Calculation with Auto-Optimization
    st.header("📊 会议费智能优化")
    
    meeting_types = ["学术研讨", "项目咨询", "项目评审"]
    meeting_fee_per_person_per_day = 500
    
    # User input for meeting days
    st.subheader("会议设置")
    col1, col2, col3 = st.columns(3)
    meeting_days = []
    
    for i, meeting_type in enumerate(meeting_types):
        with [col1, col2, col3][i]:
            days = st.number_input(f"{meeting_type}天数", min_value=1, value=1, key=f"meeting_days_{i}")
            meeting_days.append(days)
    
    # Auto-optimize participant allocation
    if total_meeting_budget > 0:
        # Calculate minimum cost for all meetings with 1 person each
        min_cost = sum(days * 1 * meeting_fee_per_person_per_day for days in meeting_days)
        
        if total_meeting_budget >= min_cost:
            # Find optimal equal participant distribution
            total_days = sum(meeting_days)
            if total_days > 0:
                # Calculate maximum equal participants possible
                max_equal_participants = total_meeting_budget // (total_days * meeting_fee_per_person_per_day)
                
                # Try different equal participant counts to maximize budget utilization
                best_participants = 1
                best_cost = min_cost
                
                for participants in range(1, max_equal_participants + 1):
                    total_cost = participants * total_days * meeting_fee_per_person_per_day
                    if total_cost <= total_meeting_budget:
                        best_participants = participants
                        best_cost = total_cost
                
                # If there's remaining budget, try to distribute it evenly
                remaining_budget = total_meeting_budget - best_cost
                if remaining_budget >= meeting_fee_per_person_per_day:
                    # Try adding one more person to each meeting if possible
                    additional_participants = remaining_budget // (total_days * meeting_fee_per_person_per_day)
                    if additional_participants > 0:
                        best_participants += additional_participants
                        best_cost = best_participants * total_days * meeting_fee_per_person_per_day
                
                # Create optimized meeting data
                meeting_data = []
                for i, meeting_type in enumerate(meeting_types):
                    days = meeting_days[i]
                    participants = best_participants
                    cost = days * participants * meeting_fee_per_person_per_day
                    meeting_data.append({
                        "会议类型": meeting_type,
                        "天数": days,
                        "参与人数": participants,
                        "会期花费(元)": cost
                    })
                
                st.subheader("优化后的会议安排")
                st.success(f"✅ 自动优化完成：每场会议 {best_participants} 人，最大化预算利用")
            else:
                meeting_data = []
                for i, meeting_type in enumerate(meeting_types):
                    meeting_data.append({
                        "会议类型": meeting_type,
                        "天数": meeting_days[i],
                        "参与人数": 0,
                        "会期花费(元)": 0
                    })
                st.warning("请设置至少一天的会议")
        else:
            meeting_data = []
            for i, meeting_type in enumerate(meeting_types):
                meeting_data.append({
                    "会议类型": meeting_type,
                    "天数": meeting_days[i],
                    "参与人数": 0,
                    "会期花费(元)": 0
                })
            st.error(f"预算不足：至少需要 {min_cost:,}元 才能安排会议")
    else:
        meeting_data = []
        for i, meeting_type in enumerate(meeting_types):
            meeting_data.append({
                "会议类型": meeting_type,
                "天数": meeting_days[i],
                "参与人数": 0,
                "会期花费(元)": 0
            })
        st.info("请设置会议费预算")
    
    meeting_df = pd.DataFrame(meeting_data)
    total_meeting_cost = meeting_df["会期花费(元)"].sum()
    
    # Display results
    st.dataframe(meeting_df, width="stretch")
    
    col1, col2, col3 = st.columns(3)
    col1.metric("会议费总计", f"{total_meeting_cost:,}元")
    col2.metric("预算利用率", f"{total_meeting_cost/total_meeting_budget*100:.1f}%" if total_meeting_budget > 0 else "0%")
    col3.metric("预算结余", f"{total_meeting_budget - total_meeting_cost:,}元")
    
    if total_meeting_cost > total_meeting_budget:
        st.warning(f"⚠️ 会议费超出预算 {total_meeting_cost - total_meeting_budget:,}元")
    elif total_meeting_cost > 0:
        st.success(f"✅ 会议费优化完成，结余 {total_meeting_budget - total_meeting_cost:,}元")
    else:
        st.info("请增加会议费预算或调整会议天数")

    # Travel Fee Calculation with Optimization
    st.header("✈️ 差旅费智能优化")
    
    if destinations:
        with st.spinner("正在优化差旅安排..."):
            travel_allocation = optimize_travel_allocation(
                destinations, travel_days, total_travel_budget,
                min_travelers, max_travelers, min_trips, max_trips, max_variance
            )
        
        if travel_allocation:
            travel_data = []
            total_travel_cost = 0
            products = []
            
            for item in travel_allocation:
                # Get one-way ticket price for display
                one_way_price = MAJOR_CITIES_RAIL_PRICES.get(item["destination"], 500)
                destination_with_price = f"{item['destination']} ({one_way_price}元)"
                
                travel_data.append({
                    "目的地": destination_with_price,
                    "出差人数": item["travelers"],
                    "出差次数": item["trips"],
                    "出差天数": item["days"],
                    "人均费用": item["cost_per_person"],
                    "总费用": item["total_cost"],
                    "人数×次数": item["product"]
                })
                total_travel_cost += item["total_cost"]
                products.append(item["product"])
            
            # Add total row
            travel_data.append({
                "目的地": "**总计**",
                "出差人数": sum(item["travelers"] for item in travel_allocation),
                "出差次数": sum(item["trips"] for item in travel_allocation),
                "出差天数": "-",
                "人均费用": "-",
                "总费用": f"**{total_travel_cost:,}**",
                "人数×次数": sum(item["product"] for item in travel_allocation)
            })
            
            travel_df = pd.DataFrame(travel_data)
            st.subheader("优化后的差旅安排")
            st.dataframe(travel_df, width="stretch")
            
            # Show optimization metrics
            col1, col2, col3, col4 = st.columns(4)
            col1.metric("差旅费总计", f"{total_travel_cost:,}元")
            col2.metric("预算利用率", f"{total_travel_cost/total_travel_budget*100:.1f}%")
            col3.metric("人数×次数范围", f"{min(products)}-{max(products)}")
            col4.metric("总出差人次", f"{sum(products)}人")
            
            # Show variance constraint and current variance
            if len(products) > 1:
                current_variance = np.var(products)
                col1, col2 = st.columns(2)
                col1.metric("当前方差", f"{current_variance:.2f}")
                col2.metric("允许最大方差", f"{max_variance:.2f}")
                
                # Show variance status
                if current_variance <= max_variance:
                    st.success(f"✅ 方差约束满足：{current_variance:.2f} ≤ {max_variance:.2f}")
                else:
                    st.warning(f"⚠️ 方差超出约束：{current_variance:.2f} > {max_variance:.2f}")
            else:
                st.info("只有一个目的地，无需计算方差")
            
            if total_travel_cost > total_travel_budget:
                st.warning(f"⚠️ 差旅费超出预算 {total_travel_cost - total_travel_budget:,}元")
            else:
                st.success(f"✅ 差旅费结余 {total_travel_budget - total_travel_cost:,}元")
        else:
            st.error("无法在当前约束下找到可行的差旅安排")
    else:
        st.info("请先设置出差目的地")

    # Total Administrative Fee
    st.header("💰 事务费总计")
    
    total_administrative_fee = total_meeting_cost + (total_travel_cost if destinations else 0)
    total_budget = total_meeting_budget + total_travel_budget
    
    col1, col2, col3 = st.columns(3)
    col1.metric("会议费", f"{total_meeting_cost:,}元")
    col2.metric("差旅费", f"{total_travel_cost if destinations else 0:,}元")
    col3.metric("事务费总计", f"{total_administrative_fee:,}元")
    
    if total_administrative_fee > total_budget:
        st.error(f"🚨 总费用超出预算 {total_administrative_fee - total_budget:,}元")
    else:
        st.success(f"✅ 总费用结余 {total_budget - total_administrative_fee:,}元")

    # Export functionality
    st.header("📥 导出数据")
    
    if st.button("导出会议费明细"):
        meeting_csv = meeting_df.to_csv(index=False).encode("utf-8-sig")
        st.download_button(
            label="下载会议费明细 CSV",
            data=meeting_csv,
            file_name="meeting_fees.csv",
            mime="text/csv"
        )
    
    if destinations and travel_allocation and st.button("导出差旅费明细"):
        travel_csv = travel_df.to_csv(index=False).encode("utf-8-sig")
        st.download_button(
            label="下载差旅费明细 CSV",
            data=travel_csv,
            file_name="travel_fees_optimized.csv",
            mime="text/csv"
        )
    


if __name__ == "__main__":
    main()
