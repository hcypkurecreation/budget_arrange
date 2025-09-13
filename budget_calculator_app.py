import streamlit as st
import sys
import os
import streamlit as st

# 设置页面配置
st.set_page_config(
    page_title="预算计算器集成应用",
    page_icon="💰",
    layout="wide"
)

# 添加自定义CSS以美化界面
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1e3a8a;
        text-align: center;
        margin-bottom: 2rem;
    }
    .sub-header {
        font-size: 1.5rem;
        color: #3b82f6;
        margin-top: 1.5rem;
        margin-bottom: 1rem;
    }
    .module-card {
        border-radius: 10px;
        padding: 1.5rem;
        margin-bottom: 1.5rem;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        background-color: #ffffff;
        transition: transform 0.2s, box-shadow 0.2s;
    }
    .module-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 10px 25px rgba(0, 0, 0, 0.1);
    }
    .module-title {
        font-size: 1.3rem;
        font-weight: bold;
        color: #1e3a8a;
        margin-bottom: 0.5rem;
    }
    .module-description {
        color: #475569;
        margin-bottom: 1rem;
    }
    .run-button {
        background-color: #3b82f6;
        color: white;
        font-weight: bold;
    }
    .run-button:hover {
        background-color: #2563eb;
    }
    .app-footer {
        margin-top: 3rem;
        padding: 1rem;
        text-align: center;
        color: #64748b;
        border-top: 1px solid #e2e8f0;
    }
</style>
""", unsafe_allow_html=True)

# 主标题
st.markdown('<div class="main-header">预算计算器集成应用</div>', unsafe_allow_html=True)

# 侧边栏导航
st.sidebar.title("功能导航")

# 初始化session_state中的选项
if 'selected_option' not in st.session_state:
    st.session_state.selected_option = "🏠 首页"

# 使用session_state中的选项来显示当前选择
option = st.sidebar.radio(
    "选择预算计算类型：",
    (
        "🏠 首页",
        "📦 材料费计算",
        "💼 劳务费计算",
        "👥 专家费计算",
        "📄 出版费计算",
        "⚡ 燃料/电费计算",
        "🧳 行政/差旅费计算"
    ),
    # 设置默认选择为session_state中的值
    index=(
        0 if st.session_state.selected_option == "🏠 首页" else
        1 if st.session_state.selected_option == "📦 材料费计算" else
        2 if st.session_state.selected_option == "💼 劳务费计算" else
        3 if st.session_state.selected_option == "👥 专家费计算" else
        4 if st.session_state.selected_option == "📄 出版费计算" else
        5 if st.session_state.selected_option == "⚡ 燃料/电费计算" else
        6
    )
)

# 更新session_state
st.session_state.selected_option = option

# 主内容区域
if option == "🏠 首页":
    st.write("欢迎使用预算计算器集成应用！")
    st.write("本应用集成了多种预算计算工具，帮助您高效规划和管理各类预算。")
    
    st.markdown('<div class="sub-header">可用功能</div>', unsafe_allow_html=True)
    
    # 功能卡片展示
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown('<div class="module-card">', unsafe_allow_html=True)
        st.markdown('<div class="module-title">📦 材料费计算</div>', unsafe_allow_html=True)
        st.markdown('<div class="module-description">智能优化材料分配，最大化预算利用。支持导入导出材料配置，设置数量限制。</div>', unsafe_allow_html=True)
        if st.button("使用此功能", key="mat_button", help="跳转到材料费计算器"):
            st.session_state.selected_option = "📦 材料费计算"
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)
        
        st.markdown('<div class="module-card">', unsafe_allow_html=True)
        st.markdown('<div class="module-title">💼 劳务费计算</div>', unsafe_allow_html=True)
        st.markdown('<div class="module-description">优化劳务费分配方案，满足博士>博士后>硕士的人数要求，支持工作时间分配。</div>', unsafe_allow_html=True)
        if st.button("使用此功能", key="labor_button", help="跳转到劳务费计算器"):
            st.session_state.selected_option = "💼 劳务费计算"
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)
        
        st.markdown('<div class="module-card">', unsafe_allow_html=True)
        st.markdown('<div class="module-title">👥 专家费计算</div>', unsafe_allow_html=True)
        st.markdown('<div class="module-description">根据总预算和每位专家费用，计算可邀请专家数量并平均分配到四场会议中。</div>', unsafe_allow_html=True)
        if st.button("使用此功能", key="expert_button", help="跳转到专家费计算器"):
            st.session_state.selected_option = "👥 专家费计算"
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="module-card">', unsafe_allow_html=True)
        st.markdown('<div class="module-title">📄 出版费计算</div>', unsafe_allow_html=True)
        st.markdown('<div class="module-description">在单价区间内，枚举满足总价=页数×册数×单价的整数解，帮助规划出版预算。</div>', unsafe_allow_html=True)
        if st.button("使用此功能", key="pub_button", help="跳转到出版费计算器"):
            st.session_state.selected_option = "📄 出版费计算"
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)
        
        st.markdown('<div class="module-card">', unsafe_allow_html=True)
        st.markdown('<div class="module-title">⚡ 燃料/电费计算</div>', unsafe_allow_html=True)
        st.markdown('<div class="module-description">根据年度电费预算与电价，计算每台服务器的功耗，支持调整服务器数量。</div>', unsafe_allow_html=True)
        if st.button("使用此功能", key="fuel_button", help="跳转到燃料/电费计算器"):
            st.session_state.selected_option = "⚡ 燃料/电费计算"
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)
        
        st.markdown('<div class="module-card">', unsafe_allow_html=True)
        st.markdown('<div class="module-title">🧳 行政/差旅费计算</div>', unsafe_allow_html=True)
        st.markdown('<div class="module-description">计算不同城市的差旅费用，优化人员和出行次数分配，最大化预算利用。</div>', unsafe_allow_html=True)
        if st.button("使用此功能", key="admin_button", help="跳转到行政/差旅费计算器"):
            st.session_state.selected_option = "🧳 行政/差旅费计算"
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)
        
    st.markdown('<div class="app-footer">预算计算器集成应用by何纯宇 © 2025</div>', unsafe_allow_html=True)

# 材料费计算模块
elif option == "📦 材料费计算":
    st.title("📦 材料费计算器")
    try:
        # 导入必要的模块
        import material_fee_calculate
        import pandas as pd
        import json
        
        # 重写材料费计算器的实现，避免使用exec
        def run_material_calculator():
            # 参数设置
            with st.sidebar:
                st.header("参数设置")
                
                # Material budget
                total_material_budget = st.number_input("材料费总预算(元)", min_value=0.0, step=100.0, value=50000.0)
                
                # Import/Export functionality
                st.subheader("📁 导入导出")
                
                # Export current materials configuration (will be updated after materials are defined)
                export_placeholder = st.empty()
                
                # Import materials configuration
                uploaded_file = st.file_uploader(
                    "📥 导入材料配置",
                    type=['json', 'csv'],
                    help="支持JSON和CSV格式的材料配置文件"
                )
                
                imported_materials = []
                if uploaded_file is not None and not st.session_state.get('file_uploaded', False):
                    try:
                        if uploaded_file.name.endswith('.json'):
                            config_data = json.load(uploaded_file)
                            if isinstance(config_data, list):
                                # Direct list of materials
                                imported_materials = config_data
                            else:
                                # Dictionary with materials key
                                imported_materials = config_data.get('materials', [])
                        elif uploaded_file.name.endswith('.csv'):
                            df = pd.read_csv(uploaded_file)
                            imported_materials = df.to_dict('records')
                        else:
                            st.error("❌ 不支持的文件格式，请使用JSON或CSV文件")
                        
                        if imported_materials:
                            # Validate imported data
                            validated_materials = []
                            for i, material in enumerate(imported_materials):
                                try:
                                    validated_material = {
                                        'name': str(material.get('name', f'材料{i+1}')),
                                        'unit_price': float(material.get('unit_price', 100.0)),
                                        'min_quantity': int(material.get('min_quantity', 0)),
                                        'max_quantity': int(material.get('max_quantity', 100))
                                    }
                                    validated_materials.append(validated_material)
                                except (ValueError, TypeError) as e:
                                    st.warning(f"⚠️ 材料 {i+1} 数据格式错误，已跳过: {str(e)}")
                                    continue
                            
                            if validated_materials:
                                st.success(f"✅ 成功导入 {len(validated_materials)} 种材料配置")
                                # Store imported materials in session state
                                st.session_state.imported_materials = validated_materials
                                # Mark file as uploaded to prevent re-import
                                st.session_state.file_uploaded = True
                            else:
                                st.error("❌ 没有有效的材料数据")
                        
                    except (json.JSONDecodeError, pd.errors.EmptyDataError, pd.errors.ParserError) as e:
                        st.error(f"❌ 文件解析失败: {str(e)}")
                        st.info("请确保文件格式正确，包含以下字段：name, unit_price, min_quantity, max_quantity")
                    except Exception as e:
                        st.error(f"❌ 导入失败: {str(e)}")
                        st.info("请确保文件格式正确，包含以下字段：name, unit_price, min_quantity, max_quantity")
                
                # Material settings
                st.subheader("材料设置")
                
                materials = []
                # Check if we have imported materials
                if 'imported_materials' in st.session_state:
                    imported_materials = st.session_state.imported_materials
                    num_materials = len(imported_materials)
                    
                    col1, col2 = st.columns([3, 1])
                    with col1:
                        st.info(f"📥 已导入 {num_materials} 种材料配置")
                    with col2:
                        if st.button("🔄 重置", help="清除导入的数据，重新开始"):
                            # 清除所有相关的会话状态变量
                            for key in ['imported_materials', 'file_uploaded', 'manual_allocation']:
                                if key in st.session_state:
                                    del st.session_state[key]
                            st.rerun()
                    
                    # Use imported materials
                    materials = imported_materials.copy()
                    
                    # Allow editing imported materials
                    st.write("**编辑导入的材料：**")
                    for i, material in enumerate(materials):
                        st.write(f"**材料 {i+1}**")
                        material_name = st.text_input(f"材料名称 {i+1}", value=material.get('name', f'材料{i+1}'), key=f"material_name_{i}")
                        unit_price = st.number_input(f"单价(元) {i+1}", min_value=0.01, value=material.get('unit_price', 100.0), step=0.01, key=f"unit_price_{i}")
                        
                        # Quantity limits
                        col1, col2 = st.columns(2)
                        with col1:
                            min_quantity = st.number_input(f"最小数量 {i+1}", min_value=0, value=material.get('min_quantity', 0), key=f"min_quantity_{i}")
                        with col2:
                            max_quantity = st.number_input(f"最大数量 {i+1}", min_value=min_quantity, value=material.get('max_quantity', 100), key=f"max_quantity_{i}")
                        
                        # Update material data
                        materials[i] = {
                            "name": material_name,
                            "unit_price": unit_price,
                            "min_quantity": min_quantity,
                            "max_quantity": max_quantity
                        }
                else:
                    # Normal material input
                    num_materials = st.number_input("材料种类数量", min_value=1, max_value=20, value=5)
                    
                    # Material details
                    for i in range(num_materials):
                        st.write(f"**材料 {i+1}**")
                        material_name = st.text_input(f"材料名称 {i+1}", value=f"材料{i+1}", key=f"material_name_{i}")
                        unit_price = st.number_input(f"单价(元) {i+1}", min_value=0.01, value=100.0, step=0.01, key=f"unit_price_{i}")
                        
                        # Quantity limits
                        col1, col2 = st.columns(2)
                        with col1:
                            min_quantity = st.number_input(f"最小数量 {i+1}", min_value=0, value=0, key=f"min_quantity_{i}")
                        with col2:
                            max_quantity = st.number_input(f"最大数量 {i+1}", min_value=min_quantity, value=100, key=f"max_quantity_{i}")
                        
                        if material_name and unit_price > 0:
                            materials.append({
                                "name": material_name,
                                "unit_price": unit_price,
                                "min_quantity": min_quantity,
                                "max_quantity": max_quantity
                            })
                
                # Update export functionality after materials are defined
                if materials:
                    config_json = pd.DataFrame(materials).to_json(orient='records')
                    with export_placeholder.container():
                        st.download_button(
                            label="📤 导出材料配置",
                            data=config_json,
                            file_name="materials_config.json",
                            mime="application/json"
                        )
            
            # Material Fee Calculation with Optimization
            st.header("📦 材料费智能优化")
            
            if materials and total_material_budget > 0:
                with st.spinner("正在优化材料分配..."):
                    material_allocation = material_fee_calculate.optimize_material_allocation(materials, total_material_budget)
                
                # Manual adjustment section
                st.subheader("🔧 手动调整")
                st.write("您可以手动调整每种材料的数量，系统会实时计算总价")
                
                # Reset button
                col1, col2 = st.columns([1, 4])
                with col1:
                    if st.button("🔄 重新优化"):
                        st.session_state.manual_allocation = material_allocation.copy()
                        st.rerun()
                
                # Initialize session state for manual allocation if not exists
                if 'manual_allocation' not in st.session_state:
                    # Ensure all quantities are within valid ranges
                    for item in material_allocation:
                        item['quantity'] = max(item['min_quantity'], min(item['quantity'], item['max_quantity']))
                        item['total_cost'] = item['quantity'] * item['unit_price']
                    st.session_state.manual_allocation = material_allocation.copy()
                
                # Manual adjustment interface
                updated_allocation = []
                for i, item in enumerate(st.session_state.manual_allocation):
                    st.write(f"**{item['name']}** (单价: {item['unit_price']:.2f}元)")
                    
                    col1, col2, col3, col4 = st.columns([1, 1, 1, 2])
                    
                    with col1:
                        if st.button("➖", key=f"decrease_{i}"):
                            if item['quantity'] > item['min_quantity']:
                                item['quantity'] -= 1
                                item['total_cost'] = item['quantity'] * item['unit_price']
                    
                    with col2:
                        # Ensure the current quantity is within the valid range
                        current_quantity = max(item['min_quantity'], min(item['quantity'], item['max_quantity']))
                        
                        current_quantity = st.number_input(
                            "数量", 
                            min_value=item['min_quantity'], 
                            max_value=item['max_quantity'], 
                            value=current_quantity,
                            key=f"quantity_{i}"
                        )
                        if current_quantity != item['quantity']:
                            item['quantity'] = current_quantity
                            item['total_cost'] = item['quantity'] * item['unit_price']
                    
                    with col3:
                        if st.button("➕", key=f"increase_{i}"):
                            if item['quantity'] < item['max_quantity']:
                                item['quantity'] += 1
                                item['total_cost'] = item['quantity'] * item['unit_price']
                    
                    with col4:
                        st.write(f"小计: {item['total_cost']:.2f}元")
                    
                    updated_allocation.append(item)
                
                # Update session state
                st.session_state.manual_allocation = updated_allocation
                material_allocation = updated_allocation
                
                if material_allocation:
                    # Calculate real-time total cost
                    total_material_cost = material_fee_calculate.calculate_total_cost(material_allocation)
                    
                    # Display current allocation summary
                    st.subheader("📊 当前分配情况")
                    
                    material_data = []
                    for item in material_allocation:
                        material_data.append({
                            "材料名称": item["name"],
                            "单价(元)": f"{item['unit_price']:.2f}",
                            "分配数量": item["quantity"],
                            "单项开支(元)": f"{item['total_cost']:.2f}",
                            "数量范围": f"{item['min_quantity']}-{item['max_quantity']}"
                        })
                    
                    # Add total row
                    material_data.append({
                        "材料名称": "**总计**",
                        "单价(元)": "-",
                        "分配数量": sum(item["quantity"] for item in material_allocation),
                        "单项开支(元)": f"**{total_material_cost:.2f}**",
                        "数量范围": "-"
                    })
                    
                    material_df = pd.DataFrame(material_data)
                    st.dataframe(material_df, width="stretch")
                    
                    # Show real-time metrics
                    col1, col2, col3, col4 = st.columns(4)
                    col1.metric("材料费总计", f"{total_material_cost:.2f}元")
                    col2.metric("预算利用率", f"{total_material_cost/total_material_budget*100:.1f}%")
                    col3.metric("预算结余", f"{total_material_budget - total_material_cost:.2f}元")
                    
                    # Show budget status
                    if total_material_cost > total_material_budget:
                        col4.metric("预算状态", "⚠️ 超支", delta=f"{total_material_cost - total_material_budget:.2f}元")
                    else:
                        col4.metric("预算状态", "✅ 正常", delta=f"{total_material_budget - total_material_cost:.2f}元")
                    
                    # Show allocation details
                    st.subheader("分配详情")
                    for item in material_allocation:
                        if item["quantity"] > 0:
                            st.write(f"• **{item['name']}**: {item['quantity']} 件 × {item['unit_price']:.2f}元 = {item['total_cost']:.2f}元")
                    
                    if total_material_cost > total_material_budget:
                        st.warning(f"⚠️ 材料费超出预算 {total_material_cost - total_material_budget:.2f}元")
                    elif total_material_cost > 0:
                        st.success(f"✅ 材料费优化完成，结余 {total_material_budget - total_material_cost:.2f}元")
                    else:
                        st.warning("⚠️ 预算不足以购买任何材料")
                else:
                    st.error("无法在当前预算下分配材料")
            elif materials:
                st.info("请设置材料费预算")
            else:
                st.info("请先设置材料种类和单价")
            
            # Export functionality
            st.header("📥 导出数据")
            
            if 'material_df' in locals() and materials and material_allocation and st.button("导出材料费明细"):
                material_csv = material_df.to_csv(index=False).encode("utf-8-sig")
                st.download_button(
                    label="下载材料费明细 CSV",
                    data=material_csv,
                    file_name="material_fees_optimized.csv",
                    mime="text/csv"
                )
            
            # Usage instructions
            st.header("📖 使用说明")
            with st.expander("如何使用材料费计算器"):
                st.markdown("""
                ### 使用步骤：
                1. **设置预算**：在左侧边栏输入材料费总预算
                2. **添加材料**：设置材料种类数量，为每种材料输入名称、单价和数量限制
                3. **自动优化**：系统会自动计算最优分配方案
                4. **手动调整**：使用加减按钮或直接输入数量进行调整
                5. **实时计算**：每次调整后系统会实时更新总价和预算状态
                6. **导出数据**：可下载CSV格式的详细明细
                
                ### 新功能特性：
                - **数量限制**：为每种材料设置最小和最大数量限制
                - **手动调整**：支持加减按钮和直接输入数量
                - **实时计算**：每次调整后立即更新总价和预算状态
                - **智能优化**：考虑数量限制的优化算法
                - **重新优化**：可随时重新进行自动优化
                - **导入导出**：支持JSON和CSV格式的材料配置导入导出
                - **配置保存**：可以保存和重复使用材料配置
                
                ### 优化策略：
                - **优先购买贵材料**：系统会按单价从高到低排序，优先购买昂贵材料
                - **便宜材料补充**：用剩余预算购买便宜材料来最大化预算利用
                - **两阶段优化**：第一阶段购买贵材料，第二阶段用便宜材料补充预算
                - **智能约束**：自动计算每种材料的最优购买数量（在限制范围内）
                - **考虑用户设定的数量上下限约束
                
                ### 导入导出功能：
                - **导出配置**：点击"导出材料配置"按钮下载JSON格式的配置文件
                - **导入配置**：上传JSON或CSV格式的配置文件，自动加载材料信息
                - **支持格式**：JSON（推荐）和CSV格式
                - **配置内容**：材料名称、单价、最小数量、最大数量
                - **编辑导入**：导入后可以继续编辑材料信息
                
                ### 注意事项：
                - 材料数量必须为正整数
                - 单价支持小数点后两位
                - 数量调整必须在设定的最小值和最大值范围内
                - 系统会实时显示预算利用率和结余情况
                - 超支时会显示警告信息
                - 导入文件必须包含正确的字段名称
                """)
        
        # 运行自定义的材料费计算器
        run_material_calculator()
        
    except Exception as e:
        st.error(f"执行材料费计算器时出错: {str(e)}")
        st.info("请确保所有必要的模块已正确安装")

# 劳务费计算模块
elif option == "💼 劳务费计算":
    st.title("💼 劳务费计算器")
    try:
        # 导入必要的模块
        import labor_budget_calculate
        import pandas as pd
        
        # 重写劳务费计算器的实现，避免使用exec
        def run_labor_calculator():
            # 参数设置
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

            # 计算可行解
            with st.spinner("正在计算可行解..."):
                solutions = labor_budget_calculate.find_feasible_solutions(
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

            best = labor_budget_calculate.pick_best_solution(solutions, objective)

            # 显示结果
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

            # 查看全部可行解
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
        
        # 运行自定义的劳务费计算器
        run_labor_calculator()
        
    except Exception as e:
        st.error(f"执行劳务费计算器时出错: {str(e)}")
        st.info("请确保所有必要的模块已正确安装")

# 专家费计算模块
elif option == "👥 专家费计算":
    st.title("👥 专家费计算器")
    try:
        # 导入专家费计算模块
        import expert_budget_calculate
        
        # 创建一个简化版本的执行函数，避免使用exec带来的缩进问题
        def run_expert_calculator():
            st.caption("根据总预算和每位专家费用，计算可邀请专家数量并平均分配到四场会议中。")

            with st.sidebar:
                st.header("参数设置")
                total_budget = st.number_input("专家费总预算(元)", min_value=1, step=1000, value=100000)
                expert_fee = st.number_input("每位专家费用(元)", min_value=1, step=100, value=5000)
                
                st.caption("四场会议：方案总体论证会、开题、中期检查、验收")

            # 计算最大专家数量
            max_experts = total_budget // expert_fee
            if max_experts == 0:
                st.error("预算不足邀请任何专家，请增加预算或降低专家费用。")
                return

            # 分配专家到4场会议
            expert_distribution = expert_budget_calculate.distribute_experts_evenly(max_experts)
            
            meeting_names = ["方案总体论证会", "开题", "中期检查", "验收"]
            
            # 创建结果表格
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
            
            # 添加总计行
            results.append({
                "会议名称": "总计",
                "专家人数": max_experts,
                "会议费用(元)": total_cost
            })

            st.subheader("专家分配方案")
            
            # 显示摘要指标
            col1, col2, col3 = st.columns(3)
            col1.metric("可邀请专家总数", max_experts)
            col2.metric("每位专家费用", f"{expert_fee:,}元")
            col3.metric("总预算使用", f"{total_cost:,}元")
            
            # 显示表格
            df = expert_budget_calculate.pd.DataFrame(results)
            st.dataframe(df, width="stretch", height=300)
            
            # 显示分配详情
            st.subheader("分配详情")
            for i, (meeting_name, expert_count) in enumerate(zip(meeting_names, expert_distribution)):
                st.write(f"**{meeting_name}**: {expert_count}位专家 ({expert_count * expert_fee:,}元)")
            
            budget_remaining = total_budget - total_cost
            if budget_remaining > 0:
                st.info(f"预算结余: {budget_remaining:,}元")
            elif budget_remaining < 0:
                st.warning(f"预算超支: {-budget_remaining:,}元")

            # CSV下载
            csv_data = df.to_csv(index=False).encode("utf-8-sig")
            st.download_button(
                label="下载分配方案 CSV",
                data=csv_data,
                file_name="expert_fee_distribution.csv",
                mime="text/csv"
            )
        
        # 运行简化版本的计算器
        run_expert_calculator()
        
    except Exception as e:
        st.error(f"执行专家费计算器时出错: {str(e)}")
        st.info("请确保 expert_budget_calculate.py 文件存在于当前目录中")

# 出版费计算模块
elif option == "📄 出版费计算":
    st.title("📄 出版费计算器")
    try:
        # 导入必要的模块
        import publication_budget_calculate
        import pandas as pd
        
        # 重写出版费计算器的实现，避免使用exec
        def run_publication_calculator():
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
                rows = publication_budget_calculate.enumerate_solutions(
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
        
        # 运行自定义的出版费计算器
        run_publication_calculator()
        
    except Exception as e:
        st.error(f"执行出版费计算器时出错: {str(e)}")
        st.info("请确保 publication_budget_calculate.py 文件存在于当前目录中")

# 燃料/电费计算模块
elif option == "⚡ 燃料/电费计算":
    st.title("⚡ 燃料/电费计算器")
    try:
        # 导入必要的模块
        import fuel_budget_calculate
        import pandas as pd
        from typing import List
        
        # 重写燃料/电费计算器的实现，避免使用exec
        def run_fuel_calculator():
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
                y = fuel_budget_calculate.compute_power_per_server(annual_budget=float(annual_budget), price_per_kwh=float(price), server_count=int(x))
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
        
        # 运行自定义的燃料/电费计算器
        run_fuel_calculator()
        
    except Exception as e:
        st.error(f"执行燃料/电费计算器时出错: {str(e)}")
        st.info("请确保 fuel_budget_calculate.py 文件存在于当前目录中")

# 行政/差旅费计算模块
elif option == "🧳 行政/差旅费计算":
    st.title("🧳 行政/差旅费计算器")
    try:
        # 导入行政/差旅费计算模块
        import administrative_fee_calculate
        
        def run_administrative_calculator():
            """运行行政/差旅费计算器，直接调用模块核心功能"""
            
            # 从模块中导入必要的常量和函数
            from administrative_fee_calculate import (
                MAJOR_CITIES_RAIL_PRICES,
                calculate_travel_cost_per_person,
                optimize_travel_allocation
            )
            import pandas as pd
            import numpy as np
            
            # 计算会议费和差旅费，与原模块保持一致的功能
            # 会议费计算部分
            st.header("📊 会议费智能优化")
            meeting_types = ["学术研讨", "项目咨询", "项目评审"]
            meeting_fee_per_person_per_day = 500
            
            # 用户输入会议天数
            st.subheader("会议设置")
            col1, col2, col3 = st.columns(3)
            meeting_days = []
            
            for i, meeting_type in enumerate(meeting_types):
                with [col1, col2, col3][i]:
                    days = st.number_input(f"{meeting_type}天数", min_value=1, value=1, key=f"meeting_days_{i}")
                    meeting_days.append(days)
            
            # 会议费总预算
            total_meeting_budget = st.number_input("会议费总预算(元)", min_value=0, step=1000, value=50000)
            
            # 自动优化参与人员分配
            if total_meeting_budget > 0:
                # 计算所有会议至少1人的最低成本
                min_cost = sum(days * 1 * meeting_fee_per_person_per_day for days in meeting_days)
                
                if total_meeting_budget >= min_cost:
                    # 寻找最优的等额参与人员分配
                    total_days = sum(meeting_days)
                    if total_days > 0:
                        # 计算可能的最大等额参与人数
                        max_equal_participants = total_meeting_budget // (total_days * meeting_fee_per_person_per_day)
                        
                        # 尝试不同的等额参与人数以最大化预算利用
                        best_participants = 1
                        best_cost = min_cost
                        
                        for participants in range(1, max_equal_participants + 1):
                            total_cost = participants * total_days * meeting_fee_per_person_per_day
                            if total_cost <= total_meeting_budget:
                                best_participants = participants
                                best_cost = total_cost
                        
                        # 如果还有剩余预算，尝试平均分配
                        remaining_budget = total_meeting_budget - best_cost
                        if remaining_budget >= meeting_fee_per_person_per_day:
                            # 尝试在可能的情况下为每个会议增加一人
                            additional_participants = remaining_budget // (total_days * meeting_fee_per_person_per_day)
                            if additional_participants > 0:
                                best_participants += additional_participants
                                best_cost = best_participants * total_days * meeting_fee_per_person_per_day
                        
                        # 创建优化后的会议数据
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
            
            # 显示会议费结果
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
            
            # 差旅费计算部分
            st.header("✈️ 差旅费智能优化")
            
            # 差旅预算
            total_travel_budget = st.number_input("差旅费总预算(元)", min_value=0, step=1000, value=100000)
            
            # 差旅参数
            st.subheader("差旅优化设置")
            num_destinations = st.number_input("出差目的地数量", min_value=1, max_value=10, value=3)
            
            # 目的地特定设置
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
            
            # 优化约束
            st.subheader("优化约束")
            min_travelers = st.number_input("最少出差人数", min_value=1, value=1)
            max_travelers = st.number_input("最多出差人数", min_value=min_travelers, value=10)
            min_trips = st.number_input("最少出差次数", min_value=1, value=1)
            max_trips = st.number_input("最多出差次数", min_value=min_trips, value=5)
            
            # 方差约束
            st.subheader("均衡性设置")
            max_variance = st.slider(
                "允许的人数×次数差距(方差)", 
                min_value=0.0, 
                max_value=100.0, 
                value=10.0, 
                step=0.5,
                help="控制不同目的地之间人数×次数乘积的差异程度，0表示完全相等，数值越大允许差异越大"
            )
            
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
                        # 获取单程票价用于显示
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
                    
                    # 添加总计行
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
                    
                    # 显示优化指标
                    col1, col2, col3, col4 = st.columns(4)
                    col1.metric("差旅费总计", f"{total_travel_cost:,}元")
                    col2.metric("预算利用率", f"{total_travel_cost/total_travel_budget*100:.1f}%")
                    col3.metric("人数×次数范围", f"{min(products)}-{max(products)}")
                    col4.metric("总出差人次", f"{sum(products)}人")
                    
                    # 显示方差约束和当前方差
                    if len(products) > 1:
                        current_variance = np.var(products)
                        col1, col2 = st.columns(2)
                        col1.metric("当前方差", f"{current_variance:.2f}")
                        col2.metric("允许最大方差", f"{max_variance:.2f}")
                        
                        # 显示方差状态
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
            
            # 事务费总计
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
            
            # 导出功能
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
        
        # 运行自定义的行政/差旅费计算器
        run_administrative_calculator()
        
    except Exception as e:
        st.error(f"执行行政/差旅费计算器时出错: {str(e)}")
        st.info("请确保 administrative_fee_calculate.py 文件存在于当前目录中")

# 添加返回首页的按钮
if option != "🏠 首页":
    if st.button("返回首页"):
        st.session_state.selected_option = "🏠 首页"
        st.rerun()