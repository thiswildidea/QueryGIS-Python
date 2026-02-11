## 修改计划

### 目标
修改 Dockerfile.postgres 文件，配置默认数据库为 shdata，用户名为 postgres，密码为 123qweasdzxc

### 修改步骤
1. **更新默认密码**
   - 将 `ENV POSTGRES_PASSWORD=postgres` 修改为 `ENV POSTGRES_PASSWORD=123qweasdzxc`

2. **更新默认数据库**
   - 将 `ENV POSTGRES_DB=postgres` 修改为 `ENV POSTGRES_DB=shdata`

### 验证
- 确认修改后的环境变量设置正确
- 确保其他配置保持不变