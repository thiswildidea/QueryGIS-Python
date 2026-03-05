import math
from  .COOR_XYZ import COOR_XYZ
from  .COOR_BLH import COOR_BLH
from  .dEllipse import dEllipse
from  .PROJ_PARA import PROJ_PARA
from  .ELLIPSE_PARA import ELLIPSE_PARA
from  .SEVEN_PARA import SEVEN_PARA
from  .utils import XYZ_BLH,XYZ_XYZ,BLH_XYZ,XY_LBH_Gauss,rad_dms,lattran,lontran
class SH2K_WGS1984BLH:
    def __init__(self):
        self.yyw=0
    def CoordTran(self,dY,dX,dZ):
        space_sh =COOR_XYZ()
        space_sh.X = dX
        space_sh.Y = dY
        space_sh.Z = dZ
        space_sh.X += 3457087.2659
        space_sh.Y += 256.8247
        cgcs2000 =dEllipse()
        cgcs2000.a = 6378137
        cgcs2000.e_squre = 0.00669438002290
        wgs84 =dEllipse()
        wgs84.a = 6378137
        wgs84.e_squre = 0.00669437999013
        space_shblh =COOR_BLH()
        space_84blh =COOR_BLH()
        space_shXYZ =COOR_XYZ()
        space_84XYZ =COOR_XYZ()
        space_sh.Z = 0.0
        space_shblh = XY_LBH_Gauss(space_sh, cgcs2000, 1)
        space_shblh.H = dZ
        space_shXYZ = BLH_XYZ(space_shblh, cgcs2000)
        space_84XYZ = XYZ_XYZ(space_shXYZ, 4)
        space_84blh = XYZ_BLH(space_84XYZ, wgs84)
        coords = COOR_XYZ()
        Bb=rad_dms(space_84blh.B)
        Ll=rad_dms(space_84blh.L)
        coords.Y = lattran(Bb,Bb,Bb)
        coords.X = lontran(Ll,Ll,Ll)
        coords.Z = space_84blh.H
        return coords