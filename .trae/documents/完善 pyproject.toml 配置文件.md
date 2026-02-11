# 完善 pyproject.toml 配置文件计划

## 问题分析

通过对项目代码的分析，发现 pyproject.toml 文件存在以下问题：

1. **项目基本信息不准确**：
   - 项目名称为 "app"，但实际项目使用 "querygis" 作为主包名
   - 缺少项目描述和其他基本信息

2. **依赖管理问题**：
   - 缺少必要的依赖：如 sanic_json（在 serv.py 中使用）
   - 存在未使用的依赖：如 langchain、ollama、pandasai 等
   - 依赖版本可能需要更新

3. **配置不完整**：
   - 缺少 packages 配置，导致 Poetry 可能无法正确识别项目结构
   - 缺少一些 Poetry 配置项

4. **代码中的依赖问题**：
   - serv.py 中使用了 sanic_json 但没有导入
   - text2_sql_service.py 中使用了 MysqlUtil 和 DateEncoder，但没有定义或导入

## 完善计划

### 1. 修正项目基本信息
- 更新项目名称为 "querygis"
- 添加项目描述
- 修正其他基本信息

### 2. 优化依赖管理
- 添加必要的依赖：sanic_json
- 移除未使用的依赖
- 确保所有使用的依赖都已正确配置
- 更新依赖版本

### 3. 完善配置项
- 添加 packages 配置，指定项目的包结构
- 修正其他配置项

### 4. 代码修复建议
- 修复 serv.py 中的 sanic_json 导入问题
- 修复 text2_sql_service.py 中的 MysqlUtil 和 DateEncoder 引用问题

## 预期结果

通过以上修改，pyproject.toml 文件将更加准确地反映项目的实际情况，确保依赖管理正确，并且项目能够正常构建和运行。