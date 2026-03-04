import re


def construct_spatial_sql(table_name, query_type, condition_name):
    """
    构建PostgreSQL空间SQL查询语句
    
    Args:
        table_name: 表名
        query_type: 查询类型，可选值："数据", "面积", "中心点"
        condition_name: 条件价格名称，用于替换LIKE条件
    
    Returns:
        构建好的SQL语句
    
    Raises:
        ValueError: 当查询类型无效时
    """
    # 验证表名，防止SQL注入
    if not re.match(r'^[a-zA-Z0-9_]+(\.[a-zA-Z0-9_]+)?$', table_name):
        raise ValueError("Invalid table name")
    
    # 验证查询类型
    valid_query_types = ["数据", "面积", "中心点"]
    if query_type not in valid_query_types:
        raise ValueError(f"Invalid query type. Must be one of: {', '.join(valid_query_types)}")
    
    # 构建SQL语句
    if query_type == "数据":
        return f"SELECT t.name, st_asgeojson(t.geom) as geometry FROM {table_name} t WHERE t.name LIKE '%{condition_name}%' LIMIT 10;"
    elif query_type == "面积":
        return f"SELECT t.name, st_area(t.geom) as area FROM {table_name} t WHERE t.name LIKE '%{condition_name}%' LIMIT 10;"
    elif query_type == "中心点":
        return f"SELECT t.name, st_astext(ST_Centroid(t.geom)) as centroid FROM {table_name} t WHERE t.name LIKE '%{condition_name}%' LIMIT 10;"
    else:
        raise ValueError("Invalid query type")
