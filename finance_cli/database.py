"""
数据库模块 — 连接、初始化、CRUD 操作
"""

import sqlite3

from config import DB_PATH


def get_connection() -> sqlite3.Connection:
    """获取数据库连接（行以字典形式返回）"""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db() -> None:
    """初始化数据库：建表（如不存在）"""
    conn = get_connection()
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS entries (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            amount      REAL    NOT NULL,
            category    TEXT    NOT NULL,
            date        TEXT    NOT NULL,
            note        TEXT    DEFAULT '',
            created_at  TEXT    DEFAULT CURRENT_TIMESTAMP
        )
        """
    )
    conn.commit()
    conn.close()


def add_entry(amount: float, category: str, date: str, note: str) -> int:
    """添加一条账目，返回新记录的 ID"""
    conn = get_connection()
    cursor = conn.execute(
        "INSERT INTO entries (amount, category, date, note) VALUES (?, ?, ?, ?)",
        (amount, category, date, note or ""),
    )
    conn.commit()
    entry_id = cursor.lastrowid
    conn.close()
    return entry_id


def get_entries(
    start_date: str | None = None,
    end_date: str | None = None,
    categories: list[str] | None = None,
) -> list[dict]:
    """
    按条件查询账目列表。

    参数
    ----
    start_date : 起始日期（ISO 格式，含当日）
    end_date   : 结束日期（ISO 格式，含当日）
    categories : 分类列表，None 或空列表表示不限
    """
    conn = get_connection()
    conditions = []
    params: list = []

    if start_date:
        conditions.append("date >= ?")
        params.append(start_date)
    if end_date:
        conditions.append("date <= ?")
        params.append(end_date)
    if categories:
        placeholders = ",".join("?" for _ in categories)
        conditions.append(f"category IN ({placeholders})")
        params.extend(categories)

    where = f"WHERE {' AND '.join(conditions)}" if conditions else ""
    sql = f"SELECT id, amount, category, date, note FROM entries {where} ORDER BY date DESC, id DESC"

    rows = conn.execute(sql, params).fetchall()
    conn.close()
    return [dict(row) for row in rows]


def delete_entry(entry_id: int) -> bool:
    """按 ID 删除账目，返回是否删除成功"""
    conn = get_connection()
    cursor = conn.execute("DELETE FROM entries WHERE id = ?", (entry_id,))
    conn.commit()
    deleted = cursor.rowcount > 0
    conn.close()
    return deleted


def get_category_stats(
    start_date: str | None = None,
    end_date: str | None = None,
) -> list[dict]:
    """
    按分类汇总金额和笔数。

    返回
    ----
    [{"category": ..., "total": ..., "count": ...}, ...]，按 total 降序
    """
    conn = get_connection()
    conditions = []
    params: list = []

    if start_date:
        conditions.append("date >= ?")
        params.append(start_date)
    if end_date:
        conditions.append("date <= ?")
        params.append(end_date)

    where = f"WHERE {' AND '.join(conditions)}" if conditions else ""
    sql = f"""
        SELECT category,
               SUM(amount) AS total,
               COUNT(*)    AS count
        FROM entries
        {where}
        GROUP BY category
        ORDER BY total DESC
    """

    rows = conn.execute(sql, params).fetchall()
    conn.close()
    return [dict(row) for row in rows]
