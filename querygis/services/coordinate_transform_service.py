import json
import logging

from querygis.common import MyException
from querygis.constants import SysCodeEnum as SysCode
from querygis.shcoordtran import SH2K_WGS1984BLH
from querygis.shcoordtran import WGS84BLH_SH2KPXYZ
logger = logging.getLogger(__name__)

async def execute_coordinate_transform(x, y, coordtran_type):
    """
    执行坐标转换
    Args:
        x: 横坐标或经度
        y: 纵坐标或纬度
        coordtran_type: 坐标转换类型
    Return:
        转换后的坐标结果，格式为 {"result": {"x": value, "y": value, "z": value(可选)}}
    """
    # 参数验证
    if x is None or y is None or coordtran_type is None:
        logger.error("坐标转换参数为空")
        raise MyException(SysCode.c_9999, "坐标转换参数不能为空")
    try:
        # 尝试将x和y转换为浮点数
        x = float(x)
        y = float(y)
    except ValueError as e:
        logger.error(f"坐标参数类型错误: {e}")
        raise MyException(SysCode.c_9999, "坐标参数必须为数字")
    try:
        ctran = None
        if coordtran_type == 'SH2K_WGS1984BLH':
            ctran = SH2K_WGS1984BLH()
        elif coordtran_type == 'WGS84BLH_SH2KPXYZ':
            ctran = WGS84BLH_SH2KPXYZ()
        else:
            logger.error(f"不支持的坐标转换类型: {coordtran_type}")
            raise MyException(SysCode.c_9999, f"不支持的坐标转换类型: {coordtran_type}")
        if ctran:
            xy = ctran.CoordTran(x, y, 0)
            # 验证xy是否有X和Y属性
            if not hasattr(xy, 'X') or not hasattr(xy, 'Y'):
                logger.error(f"坐标转换结果格式错误: {xy}")
                raise MyException(SysCode.c_9999, "坐标转换结果格式错误")
            # 构建新的数据结构
            result = {"x": xy.X, "y": xy.Y}
            # 如果有Z属性，也包含在内
            if hasattr(xy, 'Z'):
                result["z"] = xy.Z
            return json.dumps({"result": result}, ensure_ascii=False)
        else:
            logger.error("坐标转换类初始化失败")
            raise MyException(SysCode.c_9999, "坐标转换类初始化失败")
    except ImportError as e:
        logger.error(f"坐标转换类导入失败: {e}")
        raise MyException(SysCode.c_9999, "坐标转换类导入失败")
    except Exception as e:
        logger.error(f"坐标转换失败: {e}")
        raise MyException(SysCode.c_9999, f"坐标转换失败: {str(e)}")
