import math
from  .COOR_XYZ import COOR_XYZ
from  .COOR_BLH import COOR_BLH
from  .dEllipse import dEllipse
from  .PROJ_PARA import PROJ_PARA
from  .ELLIPSE_PARA import ELLIPSE_PARA
from  .SEVEN_PARA import SEVEN_PARA
from  .utils import XYZ_BLH,XYZ_XYZ,BLH_XYZ,XY_LBH_Gauss,XY_LBH_Gauss54,GAUSS_Z2
class SHCH_SH2K:
    def __init__(self):
        self.version=1
    def CoordTran(self, dX, dY, dH):
        space_54CH = COOR_XYZ()
        space_54CHBLH = COOR_BLH()
        cgcs2000 =  dEllipse()
        cgcs2000.a = 6378137
        cgcs2000.e_squre = 0.00669438002290
        bj54 = dEllipse()
        bj54.a = 6378245
        bj54.e_squre = 0.006693421622965943 
        space_54CH.X = dX + 3457000.0
        space_54CH.Y = dY
        space_54CH.Z = dH 
        space_54CHBLH = XY_LBH_Gauss54(space_54CH, bj54)
        space_shblh =  COOR_BLH()
        space_2000blh =  COOR_BLH()
        space_shXYZ =  COOR_XYZ()
        space_2000XYZ = COOR_XYZ()
        space_54XYZ =  COOR_XYZ() 
        space_54CHBLH.H = dH        
        space_54XYZ = BLH_XYZ(space_54CHBLH, bj54)
        space_2000XYZ =XYZ_XYZ(space_54XYZ, -1) 
        space_2000blh = XYZ_BLH(space_2000XYZ, cgcs2000)
        prjpara = PROJ_PARA()
        prjpara.dX = -3457087.2659
        prjpara.dY = -256.8247
        prjpara.dMl = 2.1199545780784672
        epara =  ELLIPSE_PARA() 
        epara.a = 6378137
        epara.b = 6356752.3141403558
        epara.fe = 1 / 298.257223563       
        result = GAUSS_Z2(space_2000blh.B, space_2000blh.L, prjpara, epara) 
        coors =  COOR_XYZ()
        coors.X = result[0]
        coors.Y = result[1]
        coors.Z = space_2000blh.H
        return coors