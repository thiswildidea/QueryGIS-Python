import math
from .COOR_XYZ import COOR_XYZ
from .COOR_BLH import COOR_BLH
from .dEllipse import dEllipse
from .PROJ_PARA import PROJ_PARA
from .ELLIPSE_PARA import ELLIPSE_PARA
from .SEVEN_PARA import SEVEN_PARA
from  .utils import XYZ_BLH,XYZ_XYZ,BLH_XYZ,XY_LBH_Gauss,\
  XY_LBH_Gauss54, BLH_XY_Gauss54,GAUSS_Z2,rad_dms,dms_rad,lattran,lontran,changeToDFM
class CoordTran:
     def __init__(self):
        self.version=1
     def SH2K_WGS1984BLH(self,dY,dX,dZ):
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
     def WGS84BLH_SH2KPXYZ(self, dL, dB, dH):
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
     def SH2K_SHCH(self, dX, dY, dH):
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
     def SHCH_SH2K(self, dX, dY, dH):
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