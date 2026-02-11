import io
import json
import logging
import re
from datetime import datetime

import duckdb
import pandas as pd
import requests

from querygis.common import MyException
from querygis.common import PostgresUtil
from querygis.constants import SysCodeEnum as SysCode
from querygis.common import DateEncoder
logger = logging.getLogger(__name__)




async def exe_sql_query(model_out_str):
    """
    执行大模型解析出的sql语句并返回结果集
    Args:
        model_out_text 大模型输出信息
    Return:
    """

    if model_out_str:
        try:
            # 尝试按'\n\n'分割，如果没有'\n\n'则直接使用原始字符串
            model_out_json = model_out_str.split("\n\n")[-1] if "\n\n" in model_out_str else model_out_str
            model_out_json = model_out_json.strip("```json\n").strip("\n```")
            if not isinstance(model_out_json, dict):
                model_out_json = json.loads(model_out_json)
            sql = model_out_json["sql"]
            if sql:
                result = PostgresUtil().query_ex(sql)
                table_schema_dict = PostgresUtil().get_multiple_tables_column_comments(["district"])
                table_schema_dict["llm"] = model_out_json
                table_schema_dict["data"] = result if result is not None else {"column": [], "result": []}
                return json.dumps(table_schema_dict, ensure_ascii=False, cls=DateEncoder)
            else:
                logger.error("数据应答大模型返回SQL语句为空")
                raise MyException(SysCode.c_9999)
        except Exception as e:
            logger.error(f"数据应答处理失败: {model_out_str} {e}")
            raise MyException(SysCode.c_9999)
    else:
        logger.error("数据应答大模型返回结果为空")
        raise MyException(SysCode.c_9999)

