"""
「添加账目」Tab
"""

import streamlit as st
import pandas as pd

from config import CATEGORIES
from database import add_entry


def render() -> None:
    """渲染添加账目表单"""
    st.subheader("添加一笔新账目")

    col_left, col_right = st.columns([1, 1])

    with col_left:
        amount = st.number_input(
            "金额（元）",
            min_value=0.01,
            step=0.01,
            format="%.2f",
            key="add_amount",
        )
        category = st.selectbox(
            "分类",
            options=CATEGORIES,
            key="add_category",
        )

    with col_right:
        date = st.date_input(
            "日期",
            value=pd.Timestamp.today(),
            key="add_date",
        )
        note = st.text_input(
            "备注（可选）",
            placeholder="例如：午餐外卖",
            key="add_note",
        )

    if st.button("✅ 添加", use_container_width=True, type="primary"):
        if amount <= 0:
            st.error("金额必须大于 0")
        else:
            entry_id = add_entry(
                amount=amount,
                category=category,
                date=date.isoformat(),
                note=note,
            )
            st.success(f"添加成功！记录 ID：{entry_id}")
            st.balloons()
