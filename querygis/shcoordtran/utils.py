import math
from  .COOR_XYZ import COOR_XYZ
from  .COOR_BLH import COOR_BLH
from  .dEllipse import dEllipse
from  .PROJ_PARA import PROJ_PARA
from  .ELLIPSE_PARA import ELLIPSE_PARA
from  .SEVEN_PARA import SEVEN_PARA
from  .CONFIG import CONFIG
def XYZ_BLH(space_coor, ellipse_ae):
        space_lbh=COOR_BLH()
        space_lbh.L = math.atan(space_coor.Y / space_coor.X)
        if space_lbh.L < 0:
            space_lbh.L += 3.14159265358979
        B0 = math.atan(space_coor.Z / math.sqrt(space_coor.X * space_coor.X + space_coor.Y * space_coor.Y))
        space_lbh.B = 0.0
        err = math.fabs(B0 - space_lbh.B)
        while err > 0.00000001:
            space_lbh.B = B0
            N = ellipse_ae.a / math.sqrt(1 - ellipse_ae.e_squre * math.sin(space_lbh.B) * math.sin(space_lbh.B))
            space_lbh.H = space_coor.Z / math.sin(space_lbh.B) - N * (1 - ellipse_ae.e_squre)
            B0 = math.atan(space_coor.Z * (N + space_lbh.H) / (math.sqrt(space_coor.X * space_coor.X + space_coor.Y * space_coor.Y) * (N * (1 - ellipse_ae.e_squre) + space_lbh.H)))
            err = math.fabs(B0 - space_lbh.B)
        space_lbh.B = B0
        N = ellipse_ae.a / math.sqrt(1 - ellipse_ae.e_squre * math.sin(space_lbh.B) * math.sin(space_lbh.B))
        space_lbh.H = math.sqrt(space_coor.X * space_coor.X + space_coor.Y * space_coor.Y) / math.cos(space_lbh.B) - N
        return space_lbh
def BLH_XYZ(lbh, ellipse_ae):
    space_XYZ=COOR_XYZ()
    N = ellipse_ae.a / math.sqrt(1 - ellipse_ae.e_squre * math.sin(lbh.B) * math.sin(lbh.B))
    space_XYZ.X = (N + lbh.H) * math.cos(lbh.B) * math.cos(lbh.L)
    space_XYZ.Y = (N + lbh.H) * math.cos(lbh.B) * math.sin(lbh.L)
    space_XYZ.Z = (N * (1 - ellipse_ae.e_squre) + lbh.H) * math.sin(lbh.B)
    return space_XYZ
def XYZ_XYZ(space_coor,typeInt):
    space_back = COOR_XYZ()
    spara = SEVEN_PARA()
    XYZ1 = [space_coor.X, space_coor.Y, space_coor.Z]
    XYZ2 = [0,0,0]
    Config=CONFIG()
    if typeInt==1:
        spara.d4 = Config.t(Config.mt[0][0])
        spara.d6 = Config.t(Config.mt[0][1])
        spara.d13 = Config.t(Config.mt[0][2])
        spara.d1000 = Config.t(Config.mt[0][3])
        spara.d18 = Config.t(Config.mt[0][4])
        spara.d27 = Config.t(Config.mt[0][5])
        spara.d25 = -Config.t(Config.mt[0][6])
        XYZ2[0] = spara.d4 + (1 + spara.d1000) * (XYZ1[0] + spara.d25 * XYZ1[1] - spara.d27 * XYZ1[2])
        XYZ2[1] = spara.d6 + (1 + spara.d1000) * (XYZ1[0] * (-spara.d25) + spara.d18 * XYZ1[2] + XYZ1[1])
        XYZ2[2] = spara.d13 + (1 + spara.d1000) * (XYZ1[0] * spara.d27 + XYZ1[2] - spara.d18 * XYZ1[1])
        space_back.X = XYZ2[0]
        space_back.Y = XYZ2[1]
        space_back.Z = XYZ2[2]
    elif typeInt==2:
        spara.d4 = Config.t(Config.mt[1][0])
        spara.d6 = Config.t(Config.mt[1][1])
        spara.d13 = Config.t(Config.mt[1][2])
        spara.d1000 = -Config.t(Config.mt[1][3])
        spara.d18 = Config.t(Config.mt[1][4])
        spara.d27 = Config.t(Config.mt[1][5])
        spara.d25 = -Config.t(Config.mt[1][6])
        XYZ2[0] = spara.d4 + (1 + spara.d1000) * (XYZ1[0] + spara.d25 * XYZ1[1] - spara.d27 * XYZ1[2])
        XYZ2[1] = spara.d6 + (1 + spara.d1000) * (XYZ1[0] * (-spara.d25) + spara.d18 * XYZ1[2] + XYZ1[1])
        XYZ2[2] = spara.d13 + (1 + spara.d1000) * (XYZ1[0] * spara.d27 + XYZ1[2] - spara.d18 * XYZ1[1])
        space_back.X = XYZ2[0]
        space_back.Y = XYZ2[1]
        space_back.Z = XYZ2[2]
    elif typeInt==3:
        spara.d4 = Config.t(Config.mt[2][0])
        spara.d6 = Config.t(Config.mt[2][1])
        spara.d13 = Config.t(Config.mt[2][2])
        spara.d1000 = -Config.t(Config.mt[2][3])
        spara.d18 = Config.t(Config.mt[2][4])
        spara.d27 = Config.t(Config.mt[2][5])
        spara.d25 = -Config.t(Config.mt[2][6])
        XYZ2[0] = spara.d4 + (1 + spara.d1000) * (XYZ1[0] + spara.d25 * XYZ1[1] - spara.d27 * XYZ1[2])
        XYZ2[1] = spara.d6 + (1 + spara.d1000) * (XYZ1[0] * (-spara.d25) + spara.d18 * XYZ1[2] + XYZ1[1])
        XYZ2[2] = spara.d13 + (1 + spara.d1000) * (XYZ1[0] * spara.d27 + XYZ1[2] - spara.d18 * XYZ1[1])
        space_back.X = XYZ2[0]
        space_back.Y = XYZ2[1]
        space_back.Z = XYZ2[2]
    elif typeInt==4:
        spara.d4 = -Config.t(Config.mt[3][0])
        spara.d6 = Config.t(Config.mt[3][1])
        spara.d13 = Config.t(Config.mt[3][2])
        spara.d1000 = -Config.t(Config.mt[3][3])
        spara.d18 = Config.t(Config.mt[3][4])
        spara.d27 = Config.t(Config.mt[3][5])
        spara.d25 = -Config.t(Config.mt[3][6])
        XYZ2[0] = spara.d4 + (1 + spara.d1000) * (XYZ1[0] + spara.d25 * XYZ1[1] - spara.d27 * XYZ1[2])
        XYZ2[1] = spara.d6 + (1 + spara.d1000) * (XYZ1[0] * (-spara.d25) + spara.d18 * XYZ1[2] + XYZ1[1])
        XYZ2[2] = spara.d13 + (1 + spara.d1000) * (XYZ1[0] * spara.d27 + XYZ1[2] - spara.d18 * XYZ1[1])
        space_back.X = XYZ2[0]
        space_back.Y = XYZ2[1]
        space_back.Z = XYZ2[2]
    elif typeInt==5:
        spara.d4 = -Config.t(Config.mt[4][0])
        spara.d6 = Config.t(Config.mt[4][1])
        spara.d13 = Config.t(Config.mt[4][2])
        spara.d1000 = -Config.t(Config.mt[4][3])
        spara.d18 = Config.t(Config.mt[4][4])
        spara.d27 = Config.t(Config.mt[4][5])
        spara.d25 = -Config.t(Config.mt[4][6])
        XYZ2[0] = spara.d4 + (1 + spara.d1000) * (XYZ1[0] + spara.d25 * XYZ1[1] - spara.d27 * XYZ1[2])
        XYZ2[1] = spara.d6 + (1 + spara.d1000) * (XYZ1[0] * (-spara.d25) + spara.d18 * XYZ1[2] + XYZ1[1])
        XYZ2[2] = spara.d13 + (1 + spara.d1000) * (XYZ1[0] * spara.d27 + XYZ1[2] - spara.d18 * XYZ1[1])
        space_back.X = XYZ2[0]
        space_back.Y = XYZ2[1]
        space_back.Z = XYZ2[2]
    elif typeInt==6:
        spara.d4 = -Config.t(Config.mt[5][0])
        spara.d6 = -Config.t(Config.mt[5][1])
        spara.d13 = -Config.t(Config.mt[5][2])
        spara.d1000 = -Config.t(Config.mt[5][3])
        spara.d18 = -Config.t(Config.mt[5][4])
        spara.d27 = -Config.t(Config.mt[5][5])
        spara.d25 = Config.t(Config.mt[5][6])
        XYZ2[0] = spara.d4 + (1 + spara.d1000) * (XYZ1[0] + spara.d25 * XYZ1[1] - spara.d27 * XYZ1[2])
        XYZ2[1] = spara.d6 + (1 + spara.d1000) * (XYZ1[0] * (-spara.d25) + spara.d18 * XYZ1[2] + XYZ1[1])
        XYZ2[2] = spara.d13 + (1 + spara.d1000) * (XYZ1[0] * spara.d27 + XYZ1[2] - spara.d18 * XYZ1[1])
        space_back.X = XYZ2[0]
        space_back.Y = XYZ2[1]
        space_back.Z = XYZ2[2]
    elif typeInt==7:
        spara.d4 = -Config.t(Config.mt[6][0])
        spara.d6 = -Config.t(Config.mt[6][1])
        spara.d13 = -Config.t(Config.mt[6][2])
        spara.d1000 = -Config.t(Config.mt[6][3])
        spara.d18 = -Config.t(Config.mt[6][4])
        spara.d27 = -Config.t(Config.mt[6][5])
        spara.d25 = Config.t(Config.mt[6][6])
        XYZ2[0] = spara.d4 + (1 + spara.d1000) * (XYZ1[0] + spara.d25 * XYZ1[1] - spara.d27 * XYZ1[2])
        XYZ2[1] = spara.d6 + (1 + spara.d1000) * (XYZ1[0] * (-spara.d25) + spara.d18 * XYZ1[2] + XYZ1[1])
        XYZ2[2] = spara.d13 + (1 + spara.d1000) * (XYZ1[0] * spara.d27 + XYZ1[2] - spara.d18 * XYZ1[1])
        space_back.X = XYZ2[0]
        space_back.Y = XYZ2[1]
        space_back.Z = XYZ2[2]
    elif typeInt==-1:
        spara.d4 = -Config.t(Config.mt[7][0])
        spara.d6 = -Config.t(Config.mt[7][1])
        spara.d13 = -Config.t(Config.mt[7][2])
        spara.d1000 = -Config.t(Config.mt[7][3])
        spara.d18 = -Config.t(Config.mt[7][4])
        spara.d27 = -Config.t(Config.mt[7][5])
        spara.d25 = Config.t(Config.mt[7][6])
        XYZ2[0] = spara.d4 + (1 + spara.d1000) * (XYZ1[0] + spara.d25 * XYZ1[1] - spara.d27 * XYZ1[2])
        XYZ2[1] = spara.d6 + (1 + spara.d1000) * (XYZ1[0] * (-spara.d25) + spara.d18 * XYZ1[2] + XYZ1[1])
        XYZ2[2] = spara.d13 + (1 + spara.d1000) * (XYZ1[0] * spara.d27 + XYZ1[2] - spara.d18 * XYZ1[1])
        space_back.X = XYZ2[0]
        space_back.Y = XYZ2[1]
        space_back.Z = XYZ2[2]
    elif typeInt==-2:
        spara.d4 = -Config.t(Config.mt[8][0])
        spara.d6 = -Config.t(Config.mt[8][1])
        spara.d13 = -Config.t(Config.mt[8][2])
        spara.d1000 = Config.t(Config.mt[8][3])
        spara.d18 = -Config.t(Config.mt[8][4])
        spara.d27 = -Config.t(Config.mt[8][5])
        spara.d25 = -Config.t(Config.mt[8][6])
        XYZ2[0] = spara.d4 + (1 + spara.d1000) * (XYZ1[0] + spara.d25 * XYZ1[1] - spara.d27 * XYZ1[2])
        XYZ2[1] = spara.d6 + (1 + spara.d1000) * (XYZ1[0] * (-spara.d25) + spara.d18 * XYZ1[2] + XYZ1[1])
        XYZ2[2] = spara.d13 + (1 + spara.d1000) * (XYZ1[0] * spara.d27 + XYZ1[2] - spara.d18 * XYZ1[1])
        space_back.X = XYZ2[0]
        space_back.Y = XYZ2[1]
        space_back.Z = XYZ2[2]
    elif typeInt==-3:
        spara.d4 = -Config.t(Config.mt[9][0])
        spara.d6 = -Config.t(Config.mt[9][1])
        spara.d13 = -Config.t(Config.mt[9][2])
        spara.d1000 = Config.t(Config.mt[9][3])
        spara.d18 = -Config.t(Config.mt[9][4])
        spara.d27 = -Config.t(Config.mt[9][5])
        spara.d25 = Config.t(Config.mt[9][6])
        XYZ2[0] = spara.d4 + (1 + spara.d1000) * (XYZ1[0] + spara.d25 * XYZ1[1] - spara.d27 * XYZ1[2])
        XYZ2[1] = spara.d6 + (1 + spara.d1000) * (XYZ1[0] * (-spara.d25) + spara.d18 * XYZ1[2] + XYZ1[1])
        XYZ2[2] = spara.d13 + (1 + spara.d1000) * (XYZ1[0] * spara.d27 + XYZ1[2] - spara.d18 * XYZ1[1])
        space_back.X = XYZ2[0]
        space_back.Y = XYZ2[1]
        space_back.Z = XYZ2[2]
    elif typeInt==-4:
        spara.d4 = Config.t(Config.mt[10][0])
        spara.d6 = -Config.t(Config.mt[10][1])
        spara.d13 = -Config.t(Config.mt[10][2])
        spara.d1000 = Config.t(Config.mt[10][3])
        spara.d18 = -Config.t(Config.mt[10][4])
        spara.d27 = -Config.t(Config.mt[10][5])
        spara.d25 = Config.t(Config.mt[10][6])
        XYZ2[0] = spara.d4 + (1 + spara.d1000) * (XYZ1[0] + spara.d25 * XYZ1[1] - spara.d27 * XYZ1[2])
        XYZ2[1] = spara.d6 + (1 + spara.d1000) * (XYZ1[0] * (-spara.d25) + spara.d18 * XYZ1[2] + XYZ1[1])
        XYZ2[2] = spara.d13 + (1 + spara.d1000) * (XYZ1[0] * spara.d27 + XYZ1[2] - spara.d18 * XYZ1[1])
        space_back.X = XYZ2[0]
        space_back.Y = XYZ2[1]
        space_back.Z = XYZ2[2]
    elif typeInt==-5:
        spara.d4 = Config.t(Config.mt[11][0])
        spara.d6 = -Config.t(Config.mt[11][1])
        spara.d13 = -Config.t(Config.mt[11][2])
        spara.d1000 = Config.t(Config.mt[11][3])
        spara.d18 = -Config.t(Config.mt[11][4])
        spara.d27 = -Config.t(Config.mt[11][5])
        spara.d25 = Config.t(Config.mt[11][6])
        XYZ2[0] = spara.d4 + (1 + spara.d1000) * (XYZ1[0] + spara.d25 * XYZ1[1] - spara.d27 * XYZ1[2])
        XYZ2[1] = spara.d6 + (1 + spara.d1000) * (XYZ1[0] * (-spara.d25) + spara.d18 * XYZ1[2] + XYZ1[1])
        XYZ2[2] = spara.d13 + (1 + spara.d1000) * (XYZ1[0] * spara.d27 + XYZ1[2] - spara.d18 * XYZ1[1])
        space_back.X = XYZ2[0]
        space_back.Y = XYZ2[1]
        space_back.Z = XYZ2[2]
    elif typeInt==-6:
        spara.d4 = Config.t(Config.mt[12][0])
        spara.d6 = Config.t(Config.mt[12][1])
        spara.d13 = Config.t(Config.mt[12][2])
        spara.d1000 = Config.t(Config.mt[12][3])
        spara.d18 = Config.t(Config.mt[12][4])
        spara.d27 = Config.t(Config.mt[12][5])
        spara.d25 = -Config.t(Config.mt[12][6])
        XYZ2[0] = spara.d4 + (1 + spara.d1000) * (XYZ1[0] + spara.d25 * XYZ1[1] - spara.d27 * XYZ1[2])
        XYZ2[1] = spara.d6 + (1 + spara.d1000) * (XYZ1[0] * (-spara.d25) + spara.d18 * XYZ1[2] + XYZ1[1])
        XYZ2[2] = spara.d13 + (1 + spara.d1000) * (XYZ1[0] * spara.d27 + XYZ1[2] - spara.d18 * XYZ1[1])
        space_back.X = XYZ2[0]
        space_back.Y = XYZ2[1]
        space_back.Z = XYZ2[2]
    elif typeInt==-7:
        spara.d4 = Config.t(Config.mt[13][0])
        spara.d6 = Config.t(Config.mt[13][1])
        spara.d13 = Config.t(Config.mt[13][2])
        spara.d1000 = Config.t(Config.mt[13][3])
        spara.d18 = Config.t(Config.mt[13][4])
        spara.d27 = Config.t(Config.mt[13][5])
        spara.d25 = -Config.t(Config.mt[12][6])
        XYZ2[0] = spara.d4 + (1 + spara.d1000) * (XYZ1[0] + spara.d25 * XYZ1[1] - spara.d27 * XYZ1[2])
        XYZ2[1] = spara.d6 + (1 + spara.d1000) * (XYZ1[0] * (-spara.d25) + spara.d18 * XYZ1[2] + XYZ1[1])
        XYZ2[2] = spara.d13 + (1 + spara.d1000) * (XYZ1[0] * spara.d27 + XYZ1[2] - spara.d18 * XYZ1[1])
        space_back.X = XYZ2[0]
        space_back.Y = XYZ2[1]
        space_back.Z = XYZ2[2]
    return space_back
def XY_LBH_Gauss(space_coor, ellipse_ae,isShCS):
    space_lbh1 =COOR_BLH()
    L0=0
    B0=0
    e2 = ellipse_ae.e_squre
    if bool(isShCS):
        L0 = 2.1199545780784672
        B0 = 0.54532221701579509
    else:
        L0 = 2.146754980
        B0 = 0.0
    resultf= GAUSS_F(space_coor.X, space_coor.Y, L0, ellipse_ae)    
    space_lbh1.B = resultf[0]
    space_lbh1.L = resultf[1]
    space_lbh1.H = 0.0
    return space_lbh1
def GAUSS_F(dX, dY, mdl, e_para):
    e1 = math.sqrt(e_para.e_squre)
    e2 = e1 / math.sqrt(1 - e_para.e_squre)
    Bf = DidianB(dX, e_para.a, e1)
    resultf= FanSuan(e_para.a, Bf, dY, e1, e2, mdl)
    return resultf
def DidianB(xf, af, ef):
    m0 = af * (1 - ef * ef)
    m2 = (3.0 * ef * ef * m0) / 2
    m4 = (5.0 * ef * ef * m2) / 4
    m6 = (7.0 * ef * ef * m4) / 6
    m8 = (9.0 * ef * ef * m6) / 8
    a0 = m0 + m2 / 2.0 + 3.0 * m4 / 8 + 5.0 * m6 / 16 + 35.0 * m8 / 128
    a2 = m2 / 2.0 + m4 / 2.0 + 15.0 * m6 / 32.0 + 7.0 * m8 / 16
    a4 = m4 / 8.0 + 3.0 * m6 / 16 + 7.0 * m8 / 32
    a6 = m6 / 32.0 + m8 / 16.0
    a8 = m8 / 128.0
    B=0
    B0 = xf / a0
    while True:
        F = -(a2 * math.sin(2 * B0)) / 2.0 + (a4 * math.sin(4 * B0)) / 4.0 - (a6 * math.sin(6 * B0)) / 6.0 + (a8 * math.sin(8 * B0)) / 8.0
        B = (xf - F) / a0
        if math.fabs(B0 - B) <= 0.00000000001:
            break
        B0 = B
    return B
def FanSuan(a,Bf,y,E1,E2,Lf0):
    Nf = a / math.sqrt(1 - E1 * E1 * math.sin(Bf) * math.sin(Bf))
    Mf = (a * (1 - E1 * E1)) / math.pow((1 - E1 * E1 * math.sin(Bf) * math.sin(Bf)), 1.5)
    nf = E2 * E2 * math.cos(Bf) * math.cos(Bf)
    tf = math.tan(Bf)
    B = Bf - (tf * y * y) / (2.0 * Mf * Nf) + tf * math.pow(y, 4) * (5 + 3 * tf * tf + nf * nf - 9 * tf * tf * nf * nf) / (24 * Mf * math.pow(Nf, 3)) - tf * math.pow(y, 6) * (61 + 90 * tf * tf + 45 * math.pow(tf, 4)) / (720 * Mf * math.pow(Nf, 5))
    L = Lf0 + y / (Nf * math.cos(Bf)) - math.pow(y, 3) * (1 + 2 * tf * tf + nf * nf) / (6 * math.pow(Nf, 3) * math.cos(Bf)) + math.pow(y, 5) * (5 + 28 * tf * tf + 24 * math.pow(tf, 4) + 6 * nf * nf + 8 * tf * tf * nf * nf) / (120 * math.pow(Nf, 5) * math.cos(Bf))
    return [B, L]
def rad_dms(a):
    a = a * 206264.806247096363
    sign = -1.0 if a < 0.0 else 1.0
    a = math.fabs(a)
    d = int(a / 3600.0 + 0.0000001)
    a = a - d * 3600.0
    if a < 0.0:
        d = d - 1
        a = a + 3600.0
    m = int(a / 60.0 + 0.0001)
    a = a - m * 60.0 
    if a < 0.0:
        m = m - 1
        a = a + 60.0
    a = d * 10000.0 + m * 100.0 + a
    return a * sign
def GAUSS_Z2(dB, dL, p_para, e_para):
    e1 = math.sqrt(e_para.a * e_para.a - e_para.b * e_para.b) / e_para.a
    e2 = math.sqrt(e_para.a * e_para.a - e_para.b * e_para.b) / e_para.b
    l = dL - p_para.dMl
    X = HuChang(dB, e_para.a, e1)
    result= ZhengSuan(dB, l, X, e1, e2, e_para.a)
    resultgus = [ result[0] + p_para.dX, result[1] + p_para.dY ]
    return resultgus
def ZhengSuan(BB,l, X, E1, E2,A):
    N = A / math.sqrt(1 - E1 * E1 * math.sin(BB) * math.sin(BB))
    t = math.tan(BB)
    n = E2 * math.cos(BB)
    x = X + (N / 2.0) * t * math.cos(BB) * math.cos(BB) * l * l + (N / 24.0) * t * math.cos(BB) * math.cos(BB) * math.cos(BB) * math.cos(BB) * (5.0 - t * t + 9.0 * n * n + 4.0 * math.pow(n, 4)) * math.pow(l, 4) + (N / 720.0) * t * math.cos(BB) * math.pow(math.cos(BB), 5) * (61.0 - 58.0 * t * t + math.pow(t, 4)) * math.pow(l, 6)
    y = N * math.cos(BB) * l + (N / 6.0) * math.pow(math.cos(BB), 3) * (1 - t * t + n * n) * l * l * l + (N / 120.0) * math.pow(math.cos(BB), 5) * (5.0 - 18.0 * t * t + math.pow(t, 4) + 14.0 * n * n - 58.0 * n * n * t * t) * math.pow(l, 5)
    result = [x, y ]
    return result
def HuChang(B,A, E):
    m0 = A * (1 - E * E)
    m2 = (3 * E * E * m0) / 2
    m4 = (5 * E * E * m2) / 4
    m6 = (7 * E * E * m4) / 6
    m8 = (9 * E * E * m6) / 8
    a0 = m0 + m2 / 2 + 3 * m4 / 8 + 5 * m6 / 16 + 35 * m8 / 128
    a2 = m2 / 2 + m4 / 2 + 15 * m6 / 32 + 7 * m8 / 16
    a4 = m4 / 8 + 3 * m6 / 16 + 7 * m8 / 32
    a6 = m6 / 32 + m8 / 16
    a8 = m8 / 128
    x = a0 * B - (a2 * math.sin(2 * B)) / 2 + (a4 * math.sin(4 * B)) / 4 - (a6 * math.sin(6 * B)) / 6 + (a8 * math.sin(8 * B)) / 8
    return x
def dms_rad(a):
    if a< 0.0:
        sign =-1.0
    else:
        sign=1.0
    a = math.fabs(a)
    d = int(((a + 0.00001) / 10000.0))
    a = a - d * 10000.0
    if a < 0.0:
        d = d - 1
        a = a + 10000
    m = int(((a + 0.00001) / 100.0))
    a = a - m * 100
    if a < 0.0:
        m = m - 1
        a = a + 100.0
    a = sign * (d * 3600.0 + m * 60.0 + a) / 206264.806247096363
    return a
def BLH_XY_Gauss54(space_lbh, ellipse_ae):
    space_XYZ2 =  COOR_XYZ()
    prjpara =  PROJ_PARA()
    prjpara.dX = -3457000.0
    prjpara.dY = 0
    prjpara.dMl = 2.1199932653
    epara =  ELLIPSE_PARA()
    epara.a = 6378245
    epara.b = 6356863.0188
    epara.fe = 1 / 298.3
    result =GAUSS_Z2(space_lbh.B, space_lbh.L, prjpara, epara)
    space_XYZ2.X = result[0]
    space_XYZ2.Y = result[1]
    space_XYZ2.Z = 0
    return space_XYZ2
def XY_LBH_Gauss54(space_coor,ellipse_ae):
     space_lbh1 = COOR_BLH()
     L0 = (121 + 28.0 / 60.0) / 180.0 * math.pi
     result =GAUSS_F(space_coor.X, space_coor.Y, L0, ellipse_ae)
     space_lbh1.B = result[0]
     space_lbh1.L = result[1]
     space_lbh1.H = 0.0
     return space_lbh1
def lattran(zb,zb1,zb2):
    d = 0
    f = 0
    m = 0
    d = float(str(zb)[0:2])
    if len(str(zb1))>2:
        f = float(str(zb1)[2:4])
    if len(str(zb2))>4:
        m = float(str(zb2)[4:])
    return d + ((m / 60) + f) / 60
def lontran(zb,zb1,zb2):
    d = 0
    f = 0
    m = 0
    d = float(str(zb)[0:3])
    if len(str(zb1))>3:
        f = float(str(zb1)[3:5])
    if len(str(zb2))>5:
        m = float(str(zb2)[5:])
    return d + ((m / 60) + f) / 60
def changeToDFM(digitalDegree):
       num = 60
       degree = int(digitalDegree)
       tmp = (digitalDegree - degree) * num
       minute = int(tmp)
       second = (tmp - minute) * num
       minutestring = ""
       if minute == 0:
           minutestring = "00"
       elif minute < 10:
           minutestring = "0" + minute
       else:
           minutestring = str(minute)
       secondstring = ""
       if second == 0:
           secondstring = "00"
       elif second < 10:
           secondstring = "0" + str(second)
       else:
           secondstring = str(second)
       degrees = str(degree) + minutestring + secondstring
       return float(degrees)