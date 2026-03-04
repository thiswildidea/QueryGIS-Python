import json
import logging

from querygis.common import MyException
from querygis.common import PostgresUtil
from querygis.constants import SysCodeEnum as SysCode
from querygis.common import DateEncoder
logger = logging.getLogger(__name__)


async def execute_simple_sql_query(sql):
    """
    执行SQL语句并只返回查询结果数据
    Args:
        sql: SQL语句
    Return:
        查询结果数据
    """
    if sql:
        try:
            result = PostgresUtil().query_ex(sql)
            return json.dumps(result if result is not None else {"column": [], "result": []}, ensure_ascii=False, cls=DateEncoder)
        except Exception as e:
            logger.error(f"执行SQL查询失败: {sql} {e}")
            raise MyException(SysCode.c_9999)
    else:
        logger.error("SQL语句为空")
        raise MyException(SysCode.c_9999)
