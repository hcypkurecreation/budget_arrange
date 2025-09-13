from typing import List, Dict
import pandas as pd  # type: ignore
import streamlit as st
from typing import List, Dict


def optimize_material_allocation(materials: List[Dict], total_budget: float) -> List[Dict]:
    """
    Optimize material allocation with priority for expensive items and budget supplementation with cheaper items.
    Strategy: Buy expensive items first, then use cheaper items to fill remaining budget.
    """
    if not materials or total_budget <= 0:
        return []
    
    # Sort materials by unit price (descending) to prioritize expensive items first
    sorted_materials = sorted(materials, key=lambda x: x['unit_price'], reverse=True)
    
    remaining_budget = total_budget
    allocation = []
    
    # Phase 1: Allocate expensive items first
    for material in sorted_materials:
        unit_price = material['unit_price']
        name = material['name']
        min_quantity = material.get('min_quantity', 0)
        max_quantity = material.get('max_quantity', 1000)
        
        # Calculate maximum quantity we can afford within constraints
        max_affordable = int(remaining_budget // unit_price)
        max_quantity_constrained = min(max_quantity, max_affordable)
        
        if max_quantity_constrained >= min_quantity:
            # Allocate the maximum possible quantity within constraints
            quantity = max_quantity_constrained
            total_cost = quantity * unit_price
            
            allocation.append({
                "name": name,
                "unit_price": unit_price,
                "quantity": quantity,
                "total_cost": total_cost,
                "min_quantity": min_quantity,
                "max_quantity": max_quantity
            })
            
            remaining_budget -= total_cost
        else:
            # Cannot afford minimum quantity, but still need to include in allocation
            # Set quantity to minimum if budget allows, otherwise 0
            min_cost = min_quantity * unit_price
            if remaining_budget >= min_cost:
                quantity = min_quantity
                total_cost = min_cost
                remaining_budget -= total_cost
            else:
                quantity = 0
                total_cost = 0
            
            allocation.append({
                "name": name,
                "unit_price": unit_price,
                "quantity": quantity,
                "total_cost": total_cost,
                "min_quantity": min_quantity,
                "max_quantity": max_quantity
            })
    
    # Phase 2: Use remaining budget to supplement with cheaper items
    if remaining_budget > 0:
        # Sort by price ascending for budget supplementation
        cheap_materials = sorted(materials, key=lambda x: x['unit_price'])
        
        for material in cheap_materials:
            unit_price = material['unit_price']
            name = material['name']
            max_quantity = material.get('max_quantity', 1000)
            
            # Find the corresponding item in allocation
            for item in allocation:
                if item['name'] == name:
                    # Calculate how many more units we can add
                    additional_units = min(
                        int(remaining_budget // unit_price),
                        max_quantity - item['quantity']
                    )
                    
                    if additional_units > 0:
                        item['quantity'] += additional_units
                        item['total_cost'] = item['quantity'] * unit_price
                        remaining_budget -= additional_units * unit_price
                    break
    
    return allocation


def calculate_total_cost(allocation: List[Dict]) -> float:
    """Calculate total cost from allocation."""
    return sum(item['total_cost'] for item in allocation)


def main() -> None:
    st.set_page_config(page_title="材料费计算器", page_icon="📦", layout="wide")
    st.title("材料费计算器")
    st.caption("智能优化材料分配，最大化预算利用")

    # Sidebar for inputs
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
        
        if uploaded_file is not None and not st.session_state.get('file_uploaded', False):
            imported_materials = []  # Initialize to avoid undefined variable
            try:
                if uploaded_file.name.endswith('.json'):
                    import json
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
            materials = imported_materials
            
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
            materials = []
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
            material_allocation = optimize_material_allocation(materials, total_material_budget)
        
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
            total_material_cost = calculate_total_cost(material_allocation)
            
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
    
    if materials and material_allocation and st.button("导出材料费明细"):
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


if __name__ == "__main__":
    main()
