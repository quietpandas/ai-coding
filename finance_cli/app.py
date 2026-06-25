"""
Python Web 记账工具 — Streamlit 主入口

将所有功能模块组装为 Tab 页面。
"""

import streamlit as st

from config import CATEGORIES
from database import init_db
from ui.add_entry import render as render_add_entry
from ui.entry_list import render as render_entry_list
from ui.stats import render as render_stats
from ui.about import render as render_about

# ── 页面配置 ──────────────────────────────────────────────
st.set_page_config(
    page_title="个人记账本",
    page_icon="💰",
    layout="wide",
)

st.title("💰 个人记账本")

# ── 初始化数据库 ──────────────────────────────────────────
init_db()

# ══════════════════════════════════════════════════════════
# 侧边栏 — 全局筛选
# ══════════════════════════════════════════════════════════
st.sidebar.header("🔍 筛选条件")

col1, col2 = st.sidebar.columns(2)
with col1:
    start_date = st.date_input("开始日期", value=None, key="filter_start")
with col2:
    end_date = st.date_input("结束日期", value=None, key="filter_end")

selected_categories = st.sidebar.multiselect(
    "分类（空=全选）",
    options=CATEGORIES,
    default=CATEGORIES,
    key="filter_categories",
)

# date 对象 → ISO 字符串
start_str = start_date.isoformat() if start_date else None
end_str = end_date.isoformat() if end_date else None
cat_filter = selected_categories if selected_categories else None

st.sidebar.divider()
st.sidebar.caption("📊 个人记账本 v1.0")

# ══════════════════════════════════════════════════════════
# 主区域 — 功能 Tab
# ══════════════════════════════════════════════════════════
tab1, tab2, tab3, tab4 = st.tabs(
    ["➕ 添加账目", "📋 账目列表", "📊 分类统计", "ℹ️ 关于"]
)

with tab1:
    render_add_entry()

with tab2:
    render_entry_list(start_str, end_str, cat_filter)

with tab3:
    render_stats(start_str, end_str)

with tab4:
    render_about()
