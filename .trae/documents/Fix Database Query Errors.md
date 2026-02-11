# 修复数据库查询相关错误

## 问题分析

根据终端输出的错误信息，我们需要修复以下三个问题：

1. **错误1：`column_name` 字段不存在** (postgres_util.py:225)
   - PostgreSQL 的 `pg_attribute` 表中没有 `column_name` 字段，正确的字段名是 `attname`

2. **错误2：`'NoneType' object does not support item assignment`** (text2_sql_service.py:46)
   - 当 SQL 查询失败时，`query_ex()` 方法返回 `None`，但代码尝试将其赋值给 `table_schema_dict["data"]`

3. **错误3：`'tuple' object has no attribute 'name'`** (db_chat_api.py:34)
   - 异常处理中，尝试访问异常对象的 `name` 属性，但异常对象是一个元组

## 解决方案

### 1. 修复 PostgreSQL 系统表查询
- 修改 `postgres_util.py` 中的 `get_multiple_tables_column_comments()` 方法
- 将 SQL 查询中的 `column_name` 改为 `a.attname`

### 2. 修复 NoneType 赋值错误
- 修改 `text2_sql_service.py` 中的 `exe_sql_query()` 方法
- 在调用 `query_ex()` 后添加检查，确保返回值不是 `None`
- 当返回 `None` 时，使用空结果集 `{"column": [], "result": []}` 替代

### 3. 修复异常处理错误
- 修改 `text2_sql_service.py` 和 `db_chat_api.py` 中的异常处理
- 确保异常对象被正确处理，避免访问不存在的 `name` 属性

## 实施步骤

1. 修改 `querygis/common/postgres_util.py` 文件，修复 SQL 查询
2. 修改 `querygis/services/text2_sql_service.py` 文件，添加结果检查和修复异常处理
3. 验证修复是否解决了所有错误