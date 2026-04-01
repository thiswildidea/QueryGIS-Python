import re


def construct_spatial_sql(table_name, query_type, condition_name):
    """
    构建PostgreSQL空间SQL查询语句
    
    Args:
        table_name: 表名
        query_type: 查询类型，可选值："数据", "面积", "中心点", "边界框"
        condition_name: 条件名称，用于替换LIKE条件
    
    Returns:
        构建好的SQL语句
    
    Raises:
        ValueError: 当查询类型无效时
    """
    # 验证表名，防止SQL注入
    if not re.match(r'^[a-zA-Z0-9_]+(\.[a-zA-Z0-9_]+)?$', table_name):
        raise ValueError("Invalid table name")
    
    # 验证条件名称，防止SQL注入
    if not re.match(r'^[\u4e00-\u9fa5a-zA-Z0-9_]+$', condition_name):
        raise ValueError("Invalid condition name")
    
    # 验证查询类型
    valid_query_types = ["数据", "面积", "中心点", "边界框"]
    if query_type not in valid_query_types:
        raise ValueError(f"Invalid query type. Must be one of: {', '.join(valid_query_types)}")
    
    # 构建SQL语句
    if query_type == "数据":
        return f"SELECT t.name, st_asgeojson(t.geom) as geometry FROM {table_name} t WHERE t.name LIKE '%{condition_name}%' LIMIT 10;"
    elif query_type == "面积":
        return f"SELECT t.name, st_area(t.geom) as area FROM {table_name} t WHERE t.name LIKE '%{condition_name}%' LIMIT 10;"
    elif query_type == "中心点":
        return f"SELECT t.name, st_astext(ST_Centroid(t.geom)) as centroid FROM {table_name} t WHERE t.name LIKE '%{condition_name}%' LIMIT 10;"
    elif query_type == "边界框":
        return f"SELECT t.name, ST_XMin(ST_Extent(t.geom)) AS xmin, ST_YMin(ST_Extent(t.geom)) AS ymin, ST_XMax(ST_Extent(t.geom)) AS xmax, ST_YMax(ST_Extent(t.geom)) AS ymax FROM {table_name} t WHERE t.name LIKE '%{condition_name}%' GROUP BY t.name LIMIT 10;"
    else:
        raise ValueError("Invalid query type")
