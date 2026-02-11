# 构建镜像sanic-web:1.0
docker build --no-cache --build-arg HTTP_PROXY=http://192.168.107.184:808 --build-arg HTTPS_PROXY=http://192.168.107.184:808 -f Dockerfile.sanic -t sanic-web:1.0 .


# 构建镜像postgres-postgis:1.0
docker build --no-cache --build-arg HTTP_PROXY=http://192.168.107.184:808 --build-arg HTTPS_PROXY=http://192.168.107.184:808 -f Dockerfile.postgres -t postgres-postgis:1.0 .



docker save -o /gisquery/sanic-web:1.0.tar sanic-web:1.0

docker save -o /gisquery/postgres-postgis:1.0.tar postgres-postgis:1.0