import math
from  .COOR_XYZ import COOR_XYZ
from  .COOR_BLH import COOR_BLH
from  .dEllipse import dEllipse
from  .PROJ_PARA import PROJ_PARA
from  .ELLIPSE_PARA import ELLIPSE_PARA
from  .SEVEN_PARA import SEVEN_PARA
from  .utils import XYZ_BLH,XYZ_XYZ,BLH_XYZ,GAUSS_Z2,dms_rad,changeToDFM
class WGS84BLH_SH2KPXYZ:
    def __init__(self):
        self.version=1
    def CoordTran(self, dL, dB, dH):
        dL = changeToDFM(dL)
        dB = changeToDFM(dB)
        wgs84 = dEllipse()
        wgs84.a = 6378137
        wgs84.e_squre = 0.00669437999013
        sh2000 =dEllipse()
        sh2000.a = 6378137.0
        sh2000.e_squre = 0.00669438002290
        space_shblh = COOR_BLH()
        space_84blh = COOR_BLH()
        space_shXYZ = COOR_XYZ()
        space_84XYZ = COOR_XYZ()
        dB = dms_rad(dB)
        dL = dms_rad(dL)
        space_84blh.B = dB
        space_84blh.L = dL
        space_84blh.H = dH
        space_84XYZ = BLH_XYZ(space_84blh, wgs84)
        space_shXYZ = XYZ_XYZ(space_84XYZ, -4)
        space_shblh = XYZ_BLH(space_shXYZ, sh2000)
        space_shPXYZ=COOR_XYZ()
        prjpara =PROJ_PARA()
        prjpara.dX = -3457087.2659
        prjpara.dY = -256.8247
        prjpara.dMl = 2.1199545780784672
        epara =ELLIPSE_PARA()
        epara.a = 6378137
        epara.b = 6356752.3141403558
        epara.fe = 1 / 298.257223563
        resutl = GAUSS_Z2(space_shblh.B, space_shblh.L,prjpara, epara)
        coords = COOR_XYZ()
        coords.Y = resutl[0]
        coords.X = resutl[1]
        return coords

        