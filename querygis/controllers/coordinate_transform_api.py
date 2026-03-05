import logging

from sanic import Blueprint, request

from querygis.services.coordinate_transform_service import execute_coordinate_transform
from querygis.common.exception import MyException
from querygis.constants.code_enum import SysCodeEnum
from querygis.common.res_decorator import async_json_resp

bp = Blueprint("coordinate_transform", url_prefix="/coordinate")

@bp.get("/transform")
@async_json_resp
async def transform_coordinate(req: request.Request):
    """
    坐标转换接口
    """
    try:
        # 获取请求参数
        x = req.args.get("x")
        y = req.args.get("y")
        coordtran_type = req.args.get("coordtran_type")
        
        logging.info(f"坐标转换参数: x={x}, y={y}, coordtran_type={coordtran_type}")
        
        result = await execute_coordinate_transform(x, y, coordtran_type)
        return result
    except Exception as e:
        logging.error(f"坐标转换错误: {e}")
        raise MyException(SysCodeEnum.c_9999)
