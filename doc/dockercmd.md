# 构建镜像querygis:1.0
docker build --no-cache --build-arg HTTP_PROXY=http://192.168.107.184:808 --build-arg HTTPS_PROXY=http://192.168.107.184:808 -f Dockerfile.sanic -t querygis:1.0 .





docker run -d \
  --name querygis \
  -p 8081:8081 \
  -e ENV=test \
  -e DBUSER=postgres \
  -e DBPASSWORD=123qweasdzxc \
  -e DBDATABASE=shdata \
  -v postgres-data:/var/lib/postgresql/data \
  querygis:1.0

# 构建镜像postgres-postgis:1.0
docker build  -f Dockerfile.postgres -t postgres-postgis:1.0 .


docker run -d \
  --name postgres-postgis \
  -p 5432:5432 \
  -e POSTGRES_USER=postgres \
  -e POSTGRES_PASSWORD=123qweasdzxc \
  -e POSTGRES_DB=shdata \
  -v postgres-data:/var/lib/postgresql/data \
  postgres-postgis:1.0




# 导出镜像
docker save -o /gisquery/querygis:1.0.tar querygis:1.0

docker save -o /gisquery/postgres-postgis:1.0.tar postgres-postgis:1.0