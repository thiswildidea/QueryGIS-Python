#!/bin/bash

set -e

# 检查是否存在POSTGRES_DB环境变量
if [ -z "$POSTGRES_DB" ]; then
    echo "Error: POSTGRES_DB environment variable is not set"
    exit 1
fi

# 检查是否存在POSTGRES_USER环境变量
if [ -z "$POSTGRES_USER" ]; then
    echo "Error: POSTGRES_USER environment variable is not set"
    exit 1
fi

# 为默认数据库创建PostGIS扩展
echo "Creating PostGIS extension for database: $POSTGRES_DB"
psql -v ON_ERROR_STOP=1 --username "$POSTGRES_USER" --dbname "$POSTGRES_DB" <<-EOSQL
    -- 创建PostGIS扩展
    CREATE EXTENSION IF NOT EXISTS postgis;
    CREATE EXTENSION IF NOT EXISTS postgis_topology;
    CREATE EXTENSION IF NOT EXISTS fuzzystrmatch;
    CREATE EXTENSION IF NOT EXISTS postgis_tiger_geocoder;
    
    -- 验证扩展安装
    SELECT postgis_full_version();
    
    -- 设置权限
    GRANT ALL ON SCHEMA public TO "$POSTGRES_USER";
    
    -- 配置地理空间相关设置
    ALTER SYSTEM SET postgis.gdal_enabled_drivers = 'ENABLE_ALL';
    ALTER SYSTEM SET postgis.enable_outdb_rasters = true;
    
    -- 应用配置更改
    SELECT pg_reload_conf();
EOSQL

echo "PostGIS extension created successfully for database: $POSTGRES_DB"

# 为模板数据库创建PostGIS扩展，以便后续创建的数据库自动包含PostGIS
echo "Creating PostGIS extension for template1 database"
psql -v ON_ERROR_STOP=1 --username "$POSTGRES_USER" --dbname "template1" <<-EOSQL
    CREATE EXTENSION IF NOT EXISTS postgis;
    CREATE EXTENSION IF NOT EXISTS postgis_topology;
    CREATE EXTENSION IF NOT EXISTS fuzzystrmatch;
    CREATE EXTENSION IF NOT EXISTS postgis_tiger_geocoder;
EOSQL

echo "PostGIS extension created successfully for template1 database"

echo "PostGIS initialization completed successfully!"