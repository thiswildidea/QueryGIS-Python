-- 创建shdata数据库（指定template0解决排序规则冲突，UTF8编码）
SELECT 'CREATE DATABASE shdata 
	  WITH OWNER = postgres
	       ENCODING = ''UTF8''
	       LC_COLLATE = ''en_US.UTF-8''
	       LC_CTYPE = ''en_US.UTF-8''
	       TABLESPACE = pg_default
	       CONNECTION LIMIT = -1
	       TEMPLATE = template0'
WHERE NOT EXISTS (SELECT FROM pg_database WHERE datname = 'shdata')\gexec
-- 关键修复：指定template0模板

-- 连接到shdata数据库，启用PostGIS扩展
\c shdata

-- 启用PostGIS核心扩展（必选）
CREATE EXTENSION IF NOT EXISTS postgis;
-- 启用PostGIS拓扑扩展（可选）
CREATE EXTENSION IF NOT EXISTS postgis_topology;
-- 启用PostGIS栅格扩展（可选）
CREATE EXTENSION IF NOT EXISTS postgis_raster;
