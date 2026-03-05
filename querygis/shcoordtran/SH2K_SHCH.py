import math
from .COOR_XYZ import COOR_XYZ
from .COOR_BLH import COOR_BLH
from .dEllipse import dEllipse
from .PROJ_PARA import PROJ_PARA
from .ELLIPSE_PARA import ELLIPSE_PARA
from .SEVEN_PARA import SEVEN_PARA
from .utils import XYZ_BLH,XYZ_XYZ,BLH_XYZ,XY_LBH_Gauss,BLH_XY_Gauss54,rad_dms
class SH2K_SHCH:
    def __init__(self):
        self.version=1
    def CoordTran(self, dX, dY, dH):
        space_shblh = COOR_BLH()
        space_2000blh = COOR_BLH()
        space_shXYZ =  COOR_XYZ()
        space_2000XYZ= COOR_XYZ()
        space_shXYZ.X = dX + 3457087.2659
        space_shXYZ.Y = dY + 256.8247
        space_shXYZ.Z = dH
        cgcs2000= dEllipse()
        cgcs2000.a = 6378137
        cgcs2000.e_squre = 0.00669438002290
        bj54 =  dEllipse()
        bj54.a = 6378245
        bj54.e_squre = 0.006693421622965943
        space_shblh = XY_LBH_Gauss(space_shXYZ, cgcs2000, 1)
        space_shblh.H = dH
        space_2000XYZ = BLH_XYZ(space_shblh, cgcs2000)
        space_54XYZ =COOR_XYZ()
        space_54BLH=COOR_BLH()
        space_54XYZ = XYZ_XYZ(space_2000XYZ, 1)
        space_54BLH = XYZ_BLH(space_54XYZ, bj54)
        dB = rad_dms(space_54BLH.B)
        dL = rad_dms(space_54BLH.L)
        space_54CH= COOR_XYZ()
        space_54CH = BLH_XY_Gauss54(space_54BLH, bj54)
        result =  COOR_XYZ()
        result.X = space_54CH.X
        result.Y = space_54CH.Y
        result.Z = space_54BLH.H
        return result
