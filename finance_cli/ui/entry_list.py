"""
「账目列表」Tab — 展示、筛选结果、删除
"""

import streamlit as st
import pandas as pd

from database import get_entries, delete_entry


def render(start_date: str | None, end_date: str | None, categories: list[str] | None) -> None:
    """渲染账目列表，接受侧边栏传入的筛选条件"""
    st.subheader("账目列表")

    entries = get_entries(
        start_date=start_date,
        end_date=end_date,
        categories=categories,
    )

    if not entries:
        st.info("暂无账目记录，去「添加账目」页添加吧 ✍️")
        return

    df = pd.DataFrame(entries)
    df.columns = ["ID", "金额", "分类", "日期", "备注"]

    # ── 汇总指标 ──
    total_amount = df["金额"].sum()
    st.metric("📊 筛选结果", f"共 {len(df)} 笔，合计 ¥{total_amount:,.2f}")

    # ── 数据表格 ──
    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True,
        column_config={
            "ID": st.column_config.NumberColumn(width="small"),
            "金额": st.column_config.NumberColumn(format="¥%.2f"),
            "分类": st.column_config.TextColumn(width="medium"),
            "日期": st.column_config.TextColumn(width="medium"),
            "备注": st.column_config.TextColumn(width="large"),
        },
    )

    # ── 删除区域 ──
    st.divider()
    st.subheader("🗑️ 删除账目")

    col1, col2, col3 = st.columns([1, 1, 3])
    with col1:
        delete_id = st.number_input(
            "输入要删除的记录 ID",
            min_value=1,
            step=1,
            key="delete_id",
        )
    with col2:
        # 两个元素垂直对齐
        st.write("")
        st.write("")
        confirm = st.checkbox("确认删除", key="delete_confirm")

    if st.button("🗑️ 删除", type="secondary", disabled=not confirm):
        if delete_entry(int(delete_id)):
            st.success(f"记录 {delete_id} 已删除")
            st.rerun()
        else:
            st.error(f"未找到 ID 为 {delete_id} 的记录")
