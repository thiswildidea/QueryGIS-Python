import logging

from sanic import Blueprint, request

from querygis.services.text2_sql_service import exe_sql_query
from querygis.services.simple_sql_service import execute_simple_sql_query
from querygis.common.exception import MyException
from querygis.constants.code_enum import SysCodeEnum
from querygis.common.res_decorator import async_json_resp
from querygis.utils.spatial_sql_builder import construct_spatial_sql

bp = Blueprint("text2sql", url_prefix="/llm")

@bp.post("/process_llm_out")
@async_json_resp
async def process_llm_out(req: request.Request):
    """
    数据问答处理大模型返回SQL语句
    """
    try:
        # 获取请求体内容
        # body_content = req.body
        # # 将字节流解码为字符串
        # body_str = body_content.decode("utf-8")

        body_str = req.args.get("llm_text")

        # 用户问题
        # question_str = req.args.get("question")
        logging.info(f"query param: {body_str}")

        result = await exe_sql_query(body_str)
        return result
    except Exception as e:
        logging.error(f"Error processing LLM output: {e}")
        raise MyException(SysCodeEnum.c_9999)


@bp.get("/execute_sql")
@async_json_resp
async def execute_sql(req: request.Request):
    """
    执行传入的SQL语句并返回查询结果
    """
    try:
        # 如果提供了表名和查询类型参数，则使用construct_spatial_sql构建SQL
        table_name = req.args.get("table_name")
        query_type = req.args.get("query_type")
        condition_name = req.args.get("condition_name", "徐汇区")  # 默认值为"徐汇区"
        
        if table_name and query_type:
            try:
                sql = construct_spatial_sql(table_name, query_type, condition_name)
                logging.info(f"Constructed SQL query: {sql}")
            except ValueError as ve:
                logging.error(f"Error constructing SQL: {ve}")
                raise MyException(SysCodeEnum.c_9999, str(ve))
        else:
            logging.info(f"SQL query: {sql}")

        result = await execute_simple_sql_query(sql)
        return result
    except Exception as e:
        logging.error(f"Error executing SQL: {e}")
        raise MyException(SysCodeEnum.c_9999)
