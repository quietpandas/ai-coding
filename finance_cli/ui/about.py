"""
「关于」Tab
"""

import streamlit as st


def render() -> None:
    """渲染关于页面"""
    st.subheader("关于本应用")

    st.markdown(
        """
        这是一个基于 **Python + Streamlit + SQLite3** 的个人记账 Web 应用。

        ### ✨ 功能
        - **添加账目**：记录金额、分类、日期、备注
        - **账目列表**：按日期和分类筛选，支持按 ID 删除
        - **分类统计**：柱状图 + 明细表，一目了然

        ### 📂 预设分类
        餐饮 · 交通 · 购物 · 娱乐 · 居住 · 其他

        ### 🛠️ 技术栈
        | 层级 | 技术 |
        |------|------|
        | 前端 | Streamlit |
        | 后端 | Python |
        | 数据库 | SQLite3 |
        | 图表 | Streamlit 内置 bar_chart |
        | 数据处理 | pandas |

        ### 🚀 启动方式
        ```bash
        pip install -r requirements.txt
        streamlit run app.py
        ```
        """
    )
