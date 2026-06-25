"""
「分类统计」Tab — 柱状图 + 统计明细表
"""

import streamlit as st
import pandas as pd

from database import get_category_stats


def render(start_date: str | None, end_date: str | None) -> None:
    """渲染分类统计，接受侧边栏传入的日期筛选"""
    st.subheader("分类统计")

    stats = get_category_stats(start_date=start_date, end_date=end_date)

    if not stats:
        st.info("暂无统计数据，请先添加一些账目 📝")
        return

    # ── 整理数据 ──
    df = pd.DataFrame(stats)
    df.columns = ["分类", "总金额", "笔数"]

    grand_total = df["总金额"].sum()
    df["占比(%)"] = (df["总金额"] / grand_total * 100).round(1)

    # ── 柱状图 ──
    st.subheader("📊 各分类总金额")
    chart_df = df.set_index("分类")[["总金额"]]
    st.bar_chart(chart_df, use_container_width=True)

    # ── 统计明细表 ──
    st.subheader("📋 统计明细")

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True,
        column_config={
            "分类": st.column_config.TextColumn(width="medium"),
            "总金额": st.column_config.NumberColumn(format="¥%.2f"),
            "笔数": st.column_config.NumberColumn(width="small"),
            "占比(%)": st.column_config.ProgressColumn(
                format="%.1f%%",
                min_value=0,
                max_value=100,
            ),
        },
    )

    # ── 合计 ──
    st.caption(
        f"💰 总计：{len(df)} 个分类，{df['笔数'].sum()} 笔，合计 ¥{grand_total:,.2f}"
    )
