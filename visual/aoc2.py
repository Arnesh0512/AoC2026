import os
import shutil
import sys
import time
from collections import deque

# ================= YOUR ORIGINAL INPUT & DATA STRUCTURES =================
input = """Room "d":

dgTgTDCRdFgcSTJcDcp
MgTgStQqchRqcCWrdvC
MpMdMjpmPMWpdpMvTnr
mQtmdpdrvnwnRcCMdpm
mpwsNKsqBKCKHrQVGMd
vDMd2JgtPCQgndKMpWd
bVpMpVCrdrMdWpdnpmW
QpdQndGFnvpPfHpqsVN
QgVjpMtrFndMpRJGMSG
kJDCMdtMdQVMpMdMpgf
mMWvkMpdMpMR2pMd9SN
rdvMQdRjm9jrRSjw2Cm
QVcpdMKnKsnWmMdTctr
QpMpTNpNpMGwGWbdMmr
QMpgCrdtKBrR2fVgMmr
PTdMVGd2Bwk2pMpd9jW
MdScgsSBvTkgTghrwdM
9BdWdScVgnWbDp9VgTB
pKsjpghMSkVhKgVSpdh

#########.#########
#...#.........#...#
#.#######.#.###.###
#.#.#.#...#.....#.#
#.#.#.###.#######.#
#.#.....#...#.#.#.#
#.#.#####.###.#.#.#
#.....#.#...#.#...#
#.#####.###.#.###.#
..#...#.#.#.#......
#.#.###.#.#######.#
#.....#.#.#...#...#
#.#####.#.#.###.#.#
#.........#...#.#.#
#.#########.###.#.#
#.........#.#.#.#.#
#.#########.#.#####
#.....#...........#
#########.#########


Room "r":

MBRdpSTcnrdgcSTdpRd
MWrMCpdjrWdprRdbHmd
rmKnQHpnrmvtmrdwnKG
mrMKNMBrmWpFhP2MmpG
WwVgVnwtvNPjdWMRqTh
mbgnMKSNMQkgfNFHpMp
rpMmvBdtPhPBmQqpdPh
vCWwTtpNWMpMdMdM2sn
drWdBvBrvkdp9pdCpJt
kfjp2gsqcfSfsdp2gjQ
rPCdSDctMmMPgSp9DcN
mpFdRjmrMqGKSJpmrMW
QdMdjpWd9tPTpPpmQCr
pdDnMfGMtWQnbfdMrpW
MCMrRNdRhWmrWQgpwdm
bkS2GQpQBpWmrPSTn9t
mMpbhPCMvMWMrvCRjrm
Mdqh9HFcSMwnrRjFpmM
Mg2MpdhvTcpMpMp2dKp

#########.#########
#...#.#...#.#.....#
###.#.#.###.#.#####
#.#.#.....#...#.#.#
#.#.###.###.###.#.#
#.#...#.#.....#.#.#
#.###.#.###.###.#.#
#...#...#.....#...#
#.#.###.#.#####.#.#
..#.#.....#...#.#..
#.###.#.#.#.#######
#.#...#.#.........#
###.###.###.#.#####
#.....#.#...#.....#
#.#.#.#####.#.#####
#.#.#.#.#...#.....#
#.#####.#####.#####
#.#...............#
#########.#########


Room "R":

MCdJdpcJgjMSBp9gTDn
dmprpMjrpdpMWQVcnrm
WrmQhpMpKGrwGQCdMdp
rWrWMrmdMFhMqHvpMdp
rWKqhKV2VGpMQTdprmr
w2CrpMp9pWwGWbdWF2j
pdsGmvstdmdqV2SVfTC
KBpvNpnWmWpFgSgpFBW
dmvT2gsVtrPfgcdMNdr
tvCpJSBdkfNvCvMdKdQ
QMQSHMVDhmKBFScfcdp
WdhMTScqnPCmPMrdKJp
WMJTcDtdWpmWKpQJCvd
FMr9jdpMkMpmRJHMwcn
PMdMdJDJqgnrpFTcnMr
Mdgn9HWmvMprRfdWQMd
MSJfVnWvDSCmWFdpFDB
bThrRHrpjpWdrFcMmWr
dpSHMp2TSNMpHpKMdpM

#########.#########
#...#...#.........#
###.###.#########.#
#...#.....#.#...#.#
###.#.#####.###.###
#.....#.#.#.#.....#
#####.#.#.#.#.#####
#.#.#.............#
#.#.#.#.###.#######
..#...#...#.#......
#.#.###.###.#.#.###
#.#.#...#.....#...#
#.#.#.###.#.#.#####
#.#.#...#.#.#.....#
#.#.#.###.#.#.#.#.#
#.#.#...#.#.#.#.#.#
#.#.#.#.###.#.#.#.#
#.#.#.#...#.#.#.#.#
#########.#########


Room "B":

MpSTgSJSJ2Sn9pdbTpM
FcDgCph9HRpWQgjWdMr
pMpMQdpHpQpMmMJ2VGW
dnpksCMnvNpMKJsMdMr
MNdjb2SNdNPsT2Mdfpr
M2gTHMpwgVN9dMpMFTj
pSTDSskTBdPjR2Vs2Sp
dTgtdTHpGrmRVSgTgSp
RSDNbSTJ2qjPgTgMpTB
GdjmdRTHRqcsJTgdpdQ
WRSGbjMJNpQMFSgdQVt
rmbNW9SNd9qCFJgMdRH
dpdWMr9kBrMrmFnpnFd
bTSfnMdprpdGrmdbqkC
QJpmWRJTNMTNdwMmrpm
MWpGWrWRN9gfcTCMdRG
btbtdmrWMp9tFMKnRNm
dpmWpGdm9gGmKTdmpmr
pgjpM2Mpd9HvSTdMpHd

#########.#########
#...........#.#...#
#.###.###.###.#.###
#.#...#.#...#.#.#.#
#.#.###.###.#.#.#.#
#.#.#...#.#.#.#.#.#
#.###.#.#.###.#.#.#
#.#...#.....#.#...#
###########.#.#.###
..#.#.#...#.....#..
#.#.#.###.#.#.#.#.#
#...........#.#.#.#
#.#####.#######.#.#
#.#.....#.......#.#
###.#.###.#.#.#.#.#
#...#.#.#.#.#.#.#.#
#######.#.###.###.#
#...........#.#...#
#########.#########


Room "K":

MdMdgTnp9hp9CbgTMdB
WFhMnMmrmdtmpQcSdMr
WrdpqVhrWdrPgjpdbVj
wtWdtdnWrQhPdMCPVSB
MNvTfgtrPjpmdMrmMpd
MmMTHdtmrMwtQsVs2VM
WrpMBpVtFVdP2TgSTgp
vqsgsSnrPTdQgSTdM9B
dpMgTStFHdpfJSTg2Gd
fMpMgD2kckdWdbSgpdb
PBwgJtdtrPdQg2M9TSj
WpdRhm9GrPc2gSMPpdC
PCwNMhdMmMFpRpbsTgj
rvCdpcJckCKSVDsgnRM
FCKMpHMdWFcJMKgCQfB
WFdpSgnMGMpMbTnMdmd
rPMpSTkD2pdMPpvTdvd
MpMgTndMpTk2sSpdp9p
MSTgTsTSTcsgTST2sVp

#########.#########
#...#.....#.....#.#
#.#####.#####.###.#
#...#.#.#.....#...#
#.###.#.###.###.#.#
#...#.#.#.....#.#.#
#.###.#.###.###.###
#.#...#.#.........#
#.###.#.###.#######
..#.......#.....#..
#.#######.#.#####.#
#.#.............#.#
#.#####.#.###.###.#
#.#.....#...#.....#
###.#.#.#.#########
#.#.#.#.#.........#
#.#########.#.#####
#.........#.#.....#
#########.#########


Room "p":

MpMbBMgTckgTSgdRTpd
WQHdvBMJNPJgDcgsgSH
mrdpM2ctpWvpmFpRMdM
mrWrdTGMbsJnpQJjpmW
PHmFdpH9G9NKpmKJHFj
PpKGbdptdmwDCFMpMrp
Pd92NdThdmMpMrMBmWm
QpWdpdgJqfqTdpMGmQj
QcqkgpbNmpPBRTSNvfp
HmWm9MpdpRtpMdMsDfc
9NMPHdBMdMKMRkJTjpr
WvCPdpwNmpRMdMp9Tct
FBWdpmpKqjFSMbMrbhr
WdMbNvsBrbVd9HpdFpm
PcBMKnpmWQSgHpPpd9t
MpdMSGvVGWMpMwkdMdp
dbMpdGMpsGFHFpQSh9p
WwBmpvNpSqVdFTqBdFp
vg2VsgsgTfgT2pdvs2d

#########.#########
#.........#.#.#...#
#######.#.#.#.#.###
#.#.#...#...#.#.#.#
#.#.###.#####.#.#.#
#...#...#.........#
#.#####.#######.###
#...#.#.#.....#.#.#
#.###.#######.#.#.#
..#.#.#............
#.#.#.#####.#.#.###
#.......#...#.#...#
###.#.#####.###.#.#
#...#.#.#...#...#.#
#.#.###.###.#.#.###
#.#.....#.#.#.#...#
#.#.#.#.#.#####.#.#
#.#.#.#.#.....#.#.#
#########.#########


Room "g":

pTSJSCMdMwBMdRTpMdp
MgThMGwsVcfqV2gTVsh
MdTgnvBdSjWPgpbgSTp
r9dpVgfCpdhvTdPdMpB
PsdMgBMrPdRTgSjbVMm
vTSgTGbNPdrbMRpFMdm
pTgSBWMKGdPfSsMrbHr
pdcMrwBdvNWPJpMrPMm
Kg2c2TtFpFtdPCWFsdr
BMSjMCFqJjvdpMrQSg2
WdpTgVNMPgJpd9jWpRM
wtMSgStdknvgs2gstWd
pkJcSJqnmwJcMbpMKkN
dNrmdHWmdbHPCrbsndM
9hdpdJHPBWptPsqMKTB
mdgSghdpMpMpPdQgpMd
FpMdTSkSdMrMPnQDTsn
pdWMpSGdpkVjMpdKTMd
M2s2TgVsSqSTSgTgSgM

#########.#########
#.........#...#...#
###########.#####.#
#.#.......#.#.#...#
#.#######.#.#.#.###
#.#.#...#.....#.#.#
#.#.###.#.#####.#.#
#...#.#.......#.#.#
###.#.###.#####.#.#
..#.#.#.....#.#....
#.#.#.#.#.###.###.#
#.......#.#...#.#.#
#######.#.#.###.#.#
#.......#.....#...#
#######.#.#####.###
#.#...#.#.........#
#.###.#######.###.#
#.........#.....#.#
#########.#########


Room "s":

bgnpMdpMg2DJTJdbgTp
MbfhmWrdpTtvCKdPgdp
pdwSkjrmdMPpvTghp9h
vgCpmMWwNrQgSdpMQ2B
MBmWrmwgNmFTgMrPjMp
psGFhmMgfjr9dpPHRsM
MDjvBQSgN9HrRHFghbn
dWpdvHpTGwDhQShpdmd
vsVsCMpRVT2SVTgsqjp
BdMdtw2VgCbSdp9dMdP
WrwCrdSBdP2SgVsM9jr
wVTVsJDVkfgSMpbS2Jh
pBpMbHmMGPTJcHFTpdp
MVq2VMdMGvCmvTVTSTj
MTGMdTSckpMwcJSgSJp
bStWMCpHQSDCpQDgpFd
dphrpGMJjpdFpMFpMqB
MdTNMNpFdKBwdpwgCmW
wgTsS2sjdDsgTVgpdMp

#########.#########
#.#.........#...#.#
#.###.#########.#.#
#.#.#.#.#.#...#.#.#
#.#.#.#.#.#.###.#.#
#.#.#.....#...#...#
#.#.###.###.#####.#
#...#...#.....#...#
#.#.#.###.#######.#
..#.....#.#.#.#.#..
#######.#.#.#.#.#.#
#.#...............#
#.#.#.###.#.#######
#...#.#.#.#.......#
#######.#.###.#.###
#...........#.#...#
###########.#.#.###
#.........#.#.#...#
#########.#########


Room "9":

MBMpSJTcS2TgSTJpdpn
MrWMndphMDTSgpMdmbH
mKNpGdpSgfTMpCMP2jM
FMr9jWdnMmdMdvGFgdr
mMGwgVCrwGrWrMPjbdW
vgsDSgtvCFhFjWPprMr
M9pMdpmMWmpWpWm92ft
mKBd2V2GmQs2jF2VMmW
QdvTBpRkfkTDSVcTpmd
qSCb2VGMpFpvTndbpvS
FBdpMghRDfDSBPSqgTn
rFdRDTJjWrQCrwBvgpW
WMbGmpfpMmrdKBFgcBp
r9tMdbfcnpFnMtKCrFp
rmwMdprmdMjmbfBpMFd
mpRT2ctPDSdMmrPCdQM
rbGpchWmwTpdtWpFGMd
dMQndptPSTdRHFBdQpr
pSjMpShvTJdvpMpMVgH

#########.#########
#.....#...#.......#
#####.#.#.###.#####
#.#...#.#.#.#.#...#
#.###.#####.#.#.###
#.#...#.....#.....#
#.###.###.###.#####
#.#.#.............#
#.#.#####.#.#####.#
......#...#.....#..
#.#.###.#########.#
#.#.#...........#.#
#.#.#.#####.#######
#.#.#.....#.......#
###.#.#.###########
#...#.#.........#.#
#.#.###.#########.#
#.#.#.............#
#########.#########


Room "b":

RgpdpMTDg2JcTgScSTM
QdpmPdpMRMpFMpdp9TM
WdGWm9VdFdpd9s2dWRd
rMwVsGMBPdKnKDgpQtd
wtpRSGpNWbghbVgTtpr
b2jpdNMvNPdpr9gdKDh
PTgnpV2D2hRHrWRpdvn
WMdpMCMGpRsDVs2SjpM
mQHpS2nKk2dp9gTgTVM
qfdbSTsckgdprRdMdRg
WmphpJDNQgDfqhbHQVd
rWMcgjmWQnmdKJ2J2gB
rWMHbJNWpmwJMvMwTpr
mpbDGdrPdPnFcSDJTdm
mRtmWdNMRtrmrdMwndN
mMmdpdhRtdWMQjdCKMr
MdhpDJDGrdfBPgJfDnp
dgBdGWrpwdprwdrdpPp
MgVghpwSgJMwTMKTdKp

#########.#########
#.#.#...#.#.#.....#
#.#.#.###.#.#.###.#
#...#.#.#.......#.#
#.###.#.###########
#...#...#.....#.#.#
#.#####.#.#####.#.#
#.#.#.......#.....#
#.#.###.#####.###.#
..#.............#..
###.#.###.#########
#...#...#.........#
#.#.###.#.#.#.#.#.#
#.#.#...#.#.#.#.#.#
#.###.#.###.#.###.#
#...#.#...#.#.#.#.#
#.#.###.#.#.###.#.#
#.#.#...#.#.....#.#
#########.#########


Room "T":

RpMpMJTcBQDcJgDdpdp
wBmWpjdtKGpmwdvgHwN
M2NKnpSGdfBvpMRgpdr
9SVTVgStMhdMpqjRMKt
dpSDJCMjdMdGMrMmMpr
bTgHMrdJjmdrWrWvfhm
MpgnpvCvgstwtFHRhpm
dMgfqg2CdMmprWpW9Vj
wgJhdMgtrmwfjWQsHbM
BdpMpMpws2BrdrWbghR
mWMtWrwgSBFkfkfVDCm
mwgs2VScCPhmWmwpdpr
rdgTJDTjQh9GmvJC9MW
mMCRtpbcsdWmwCMQhpr
FJsHMdNPBRtQnKBPckt
dmRJSgjMrWdpFnpmWrd
bNmr9gJgHpRpMp9jWQd
dpWMpMdRTSkTSMrRtwC
MgHMgVSHMcVSgMdMwMp

#########.#########
#...#...#.#.#.....#
###.###.#.#.#.#.###
#.........#...#.#.#
###########.#####.#
#...............#.#
#.#.#######.#####.#
#.#.#.....#...#...#
#########.#.###.#.#
..#.....#...#.#.#..
#.#####.#.###.###.#
#.#.............#.#
#.#######.#######.#
#.............#...#
#######.#.#.###.#.#
#.....#.#.#.....#.#
#####.#######.#####
#...........#.....#
#########.#########


Room "m":

bgDCdMCdbhdTJpRC9gd
MdpvsgVGPMpCFdMrFdM
M2TCpgT2NMnrmMdmQMr
dpdWdMTnrMstFsHrPTj
KVGwsnMWrpMVqSghPMd
MpvBpsGmQjMpPDTgjMW
mvcVgnvsNdtrmMpdbjW
mdpMTNpBKBwNQMvfVTH
QhMpTG9jMmRVsgTVSTp
Hp2BMV2CKkH9cSTgnpD
MTgsndJ2c2JjpbgMmpN
RJSDtdmMNpqDT2pdHdt
MdpNwkqnPnpQJcgScnd
dgTjdHWdmMbHWQgCpwp
dMTgJcGdtMh9NFpvDgM
QTSgtrpMjRcNrPTdQSB
p9TcNQDBMdpmdwcdPpW
dhMHMmdwqSdPSMr9VBM
MTgTS2TMKCMsTMdKpKd

#########.#########
#.#.#...#...#.....#
#.#.#.#####.#.###.#
#...#.#.#...#.#.#.#
###.#.#.###.#.#.###
#...#.#.#.#.......#
#.###.#.#.#.#######
#.................#
#####.#.#.#.#.#####
....#.#.#.#.#.#.#..
#.#.###.#.###.#.#.#
#.#.#.#.#.#...#...#
#.#.#.#.#.#######.#
#.#.#...#.....#...#
#.#.#.#####.#####.#
#.#.#...#.....#...#
#.#.#.#.#####.#.#.#
#.#.#.#.#.....#.#.#
#########.#########


Room "G":

pTgCpdBMpvTBp9M9gSd
MSgNKBPV2dMPHmMWpRd
Mp9snFhRMdtW9sHrmrd
mwjpVtpKDMWrFTpF2hr
WpCMprwCmpWrvcdFpMr
WdNvfscVGF2VgHMWpQH
QcqDNpjpNr9STSHWvkM
pWpdMpSJVkfM9STHMNd
bGbDcSgG9tKMWpRMpfN
tMdpd9TNmvcDksVdpGF
rdcTStRHQpMdPJcpdNM
pbtdctwMpbgThmW9nvp
9hr9tpRDcjRJDjQhwDM
m9GrWMGmFpWMvBPSCKn
mrdMdMpdQdmbSGFCKMW
WrpTgsTSGMjMptWQSMr
WmMcJcJStRDTSGWwDBd
rMdHMpmRtdrdpMFnpdM
vMdTSTHdMRjK2SHvSgj

#########.#########
#.....#.#...#...#.#
###.###.###.###.#.#
#.#.#.#...#...#.#.#
#.#.#.#.###.###.#.#
#...#.#.#.#.#.....#
###.#.#.#.#.#####.#
#.....#.....#.#...#
#####.###.###.###.#
..#.............#..
#.#.#.#####.###.#.#
#.#.#.#.......#.#.#
#.#.#.###.#.#####.#
#...#.#...#.....#.#
#.#.#.#.###.#.###.#
#.#.#.#.#...#...#.#
###.#.#######.#.#.#
#...#.#.......#.#.#
#########.#########


Room "j":

MdJSnMdSBmMCdpJDMbp
KSjMGWdBrWMrWdmKdWp
MpdT2snrWv2NrFjbMvG
vsTSgcGrWpCwGQdWpCm
MpBMdHWmrMVBrWMFTHm
rpNWpdsfjdTfsqV2gdr
rdvtvBdmpMSqdM9dpbj
vscqgV2tWMSqSMQTVqB
dDGM9gSs2CpN9TVpMdp
JhMdVdMSJkcVscDdrpb
pdSTSgDJNmQcMdQcVjm
dTSBpJtWprmvCdhQDdm
dBMkgNWwnWp9qSpmrpW
R2TGpGrpMPBWQpMdPjW
MdndMjdrMHWdwTGMkBM
pgtMpMbsMRjbSMvdWwd
MdNFHWmpdpdNRpdMvJM
KSNmdNwNrdnrWdrWdKp
MgVsTsS2sD2sV2VsVTM

#########.#########
#.#.......#...#...#
#.#.#########.#.###
#.#.#.#.#.#.#.#...#
#.#.#.#.#.#.#.#.#.#
#.........#.#...#.#
#.###.#####.###.###
#.#...#.#...#.#...#
#####.#.###.#.#.###
....#...........#..
###.###.#.#.#.###.#
#...#...#.#.#.#...#
#.#.#.#.###.#####.#
#.#...#...#.....#.#
###.#.#.#.#.#.###.#
#...#.#.#.#.#.#...#
###.#############.#
#...#...........#.#
#########.#########


Room "J":

RgTgBdMdgGRTgDTSpdM
dMdMkhPpMQhdpvpdMfj
dVsSqTHMNKTV2gprMFp
dpgcNMpgVDcgdRpWPHp
wBMdrmMpBmMbS2dmQdm
p2GM2GrpVfBwDSTsHRj
dSsSgstbprwSfTgDSsC
RgSBpMvGdmMpvSpQDdr
r9ckV2SskHF2JBbHPCr
jpMdpgSJ2J2MpdwpMrv
dBdcpdcjbkDgJgd9pMp
pVTtMgGdtpFCwSJh9SN
MTcVTcqCM9HFTBPTsCp
RgtdJNMmdHpfdpPTMvB
pMHMjQMdMgTqJpPBdMd
McDJckDJMpJhPCdpP2d
MtrWmpWQDdWpGPgcsJn
MHdMmMjWMdHdNPBKdMp
dSTgVdMsMbgShpwgSgp

#########.#########
#.#...#.......#...#
#.###.#######.#.###
#...#.#.#.#.#...#.#
###.#.#.#.#.#####.#
#.#.........#.....#
#.#.###.#.###.#####
#...#...#.......#.#
###.#######.#.###.#
....#.......#......
#.###.###.###.#.#.#
#...#.#.#...#.#.#.#
#.#####.###.#####.#
#.#.#...........#.#
###.#.#.###.#.###.#
#.#...#.#...#...#.#
#.#########.#.#.#.#
#...........#.#.#.#
#########.#########


Room "n":

bdbSB9MdBvJTSTSTSJp
wnpdtmdMQMvSTSgSpMd
p2gTVsNWQdMpbd9TSpr
pMTCMJHKqpmWrRhpdpr
wSBvBmdgtpWmQh9jPjW
pd2gNwJTtPVhFpWbhpm
vTgSVShMtWMdFMP2gVh
bcDSJSTnvGmrQgVSTSC
rmpMtRSsTGmrwCp9Mpd
hWpgHmMcJqkqS2jWpvc
RfdpSNbHWmrwBRgsh9N
rmMDgtPMmdW9kqgTMdm
rmdh9GPnrpGMmrbgMdH
rmpTjMdMpdtMtwkgJcn
mFCbTSJcSJGMt9VdmpW
mrmrpTNFdpWbNPdMGdN
pWrdbTtWbTjWMQSpwBm
RNWMjRjMPpd2MKJDnWm
pdpMSjdTHRSgTSjdpMd

#########.#########
#...........#.....#
###.#####.###.#.#.#
#.#.#.........#.#.#
#.#######.#.#####.#
#.......#.#.....#.#
#.#####.###########
#.#...........#...#
#.#########.###.###
..#...........#....
#########.#######.#
#...............#.#
#######.###.###.#.#
#.........#...#.#.#
#.###.#.###.#.#.#.#
#.#...#...#.#.#.#.#
#.#####.###.#.#.###
#.#.......#.#.#...#
#########.#########


Room "M":

pTSTgnMSCFJTgTDgTpd
MpTgTGMdFGKDJdM9TgH
FpMgTfVtpPMpwpbsSTM
QMdJgNbqcqcSgDVcMRM
mbpMRtdpWmPJMFnpbVp
QspdHFCbtmpPdMQDjpC
m9M9cNMWrPnKCMhpMBr
mrdMdmRtrdPnMpgBdtm
KfjbMdpdKprdbSBWprm
cqgsgTSpM9jpdMV2sNF
mvDTJTgJtrd2gSCMSVN
PpPMpMpHMpdTgTkcScN
FCQSgh9pbdpMdShmbGm
MdwMpMWdmpmwDTdmWMd
RSgCWmWvVNmbspMHwSd
dMpvsf2db2VjpbpbTSC
RV2TgtdMrpdMtrdvJdp
pbSTSsqhmKG9jFVSqSM
pHMSgS2SVc2VTsgMKSM

#########.#########
#.#...............#
#.#####.#.#.###.###
#.#.....#.#...#...#
#.#######.###.#.###
#.....#.....#.#.#.#
#.###########.###.#
#...........#.#...#
#.###.###########.#
....#.......#.#.#..
#.###########.#.#.#
#.#.#...#...#.....#
#.#.###.#.#####.#.#
#.#...#.....#...#.#
#.###.###.#########
#.#.......#.#...#.#
#.###.#.#.#.#.###.#
#.#...#.#.........#
#########.#########


Room "v":

dpRgMbdpnwCdpRC9TdM
mrQdMFMR2BKfhmdPSgj
mWFMPHdMpsSNdvBQSgM
QHWpWbHMBMdGPSs2TgM
rdQhmKndrwStPSgTgBp
WrQdmMQGQgTGFJTgpwH
KGFdWPHMpdnmrFTdpdp
RjQpmwBpdMWFjwpMPhm
wBQCmprWmrWFDTgfjdt
cVjKjPHwtQhmdbpdRdQ
vJB9SNpd2kgVThMdrMt
RGpdRs2TStRSDTHPhdm
WM9chbTSgkfnKST2MmW
m9jpRjpDStpFTgTJdFt
rFTCdpnpMHMkCbMPDhM
mQdMbgsgTgTtQtpHvJd
rMpctdcgSTSjWPcgBvC
MdTjpdVpdBMdWdPdQpr
pgSTSgTSgf2jwMwdKpd

#########.#########
#.#.#.#.#.#...#...#
#.#.#.#.#.###.#.###
#.#.#.#...#.......#
#.#.#.#.###.#######
#.#.........#.#...#
#.#####.###.#.#.###
#.#.#...#.#.......#
#.#.#.#.#.#########
..#...#.....#.#....
#.###.#.#.###.#.###
#.#...#.#.....#...#
#.#.#.#.###.#.#.###
#.#.#.#.#...#.....#
#####.#.#########.#
#.....#...#.#...#.#
#.#########.#.#.###
#.#...........#...#
#########.#########


Room "N":

pnRMpMbdbsTBdMp9STd
pWvgVGPpdpnvVGPsd9p
rQdpMPkpdpWpJjwBMrM
WKg2VGpMrKtdGpbjFHW
wgTgnrdQhdsnWPVpFdr
9cBMGFhQdMCmrPMdQSh
dpmMtwSNdMsf2sSfkdp
MSsDkSgV2TStdbMdKSh
pSgHmdcBdnMFV2MRgTd
JgBMdMpvJkqjRgT2dpb
pMVkgqgchpPgVTDdbfG
pTgNMhpVMdkSgBwpdMm
9d9hMpJcBpfJdPdMpdt
wghRVSHdWMtvpQJVhRG
pdSjdpMTqgkdMrFDMmr
wTgSsNM9HpsJhrpvBpd
pTJgckqVBdJGbkSMQDd
pTjMNmQBmdHMrmbdrFC
dSgSjdpMdbgTjwVMpdM

#########.#########
#.#.............#.#
#.###.#########.#.#
#.....#.....#.....#
###.#######.###.###
#.#.#.#.....#...#.#
#.###.#####.###.#.#
#...........#.....#
###.#######.#.#####
....#...#.......#..
#######.###.#.#.#.#
#...........#.#.#.#
#.###.#####.#.###.#
#.#...#.....#...#.#
#######.###.#.#.#.#
#.......#.#.#.#.#.#
#########.#.#.#.#.#
#...........#.#.#.#
#########.#########


Room "q":

MpgTCMbpdmpSCMTDMdC
wgTgtmFT2jMpwCb2Mpr
MpdSNmrbdMNrprPdMWm
w2ndWmWvndwNWrmprPh
dnQhKGvcsHdWrWQV2VB
dWmdnWpGRpmWFHPSMdp
w2fSVsStmpWmPgVDdWp
pTHbTCMNWrKtFTMQSVH
RdMjMkTsfVcVsgBKDcn
tdTgJtdcqnPMdMd9HWK
mpdMWrRHWrKSsVpMbkn
PstKtrMdNvTcJcSdrpW
pdvgGWdDqdMtdFSMdpj
92nMdPCmPcnFCPJgTpd
dRVkStmrmrmrMmrRcSh
bhpsCdmrWrmvprQtFJB
QcpRN9NmMdPnMmpWmdM
mrdHMrdPJMpFtwnWKTB
dvTdphMHwDdMvpdKgdM

#########.#########
#.#.#.............#
#.#.###.###########
#...#.#...........#
###.#.#.###########
#.....#.#.#.#.....#
#.###.#.#.#.#.#####
#.#...#.#.........#
#.#.#.#.#.###.###.#
..#.#.......#...#..
#.#.#####.#.#####.#
#.#.#.....#.....#.#
#.#####.###.#.#.#.#
#.#.....#...#.#.#.#
###.#.#.#.#.#.#####
#...#.#.#.#.#.....#
#.#.#.#.###.#.#.###
#.#.#.#.#...#.#...#
#########.#########


Room "W":

MgCdBRSpdsnMRSgMRTM
MdWpmPpRMdKq2dRpFMd
WvGKGrRsShMNpdWpKnm
wgt9GmWMpMdqjFjrpmW
MdKNKVqhmrd2DVdmrFj
KfMmMS2BWrpdfpdfskd
MsBMpgT2khmdrRMpbNp
MBWpdSTgtprP2VpRjvN
dv2G9gSJ2f2qTSMdpTN
kpb2HRS2MFdFcJdpMJk
QndbcH9gSqBmpQcjpHW
MrRGrbGdTNWPMdFJBdt
bNMrmrMdTtmPDdmrdpt
WmpHWmbTcNrMdpdMpdN
rQSpMmFpmWQcSVJdKSt
MPCMJHW9GMWPJMdbCpN
RNPprRtmPpdWFDThM9N
mWKBdMrWMdBdWPgSdpm
dvMpMTjMdJVSHKTgTdM

#########.#########
#.#.#...#...#.....#
#.#.#.#####.#.###.#
#.....#.#.#...#.#.#
#####.#.#.###.#.###
#.....#...#.#.#...#
#####.#.###.#.###.#
#.#.............#.#
#.###.###.#######.#
..#...#.......#....
#.#.#####.#########
#.#.#.............#
#.#####.#####.#.#.#
#...#.....#...#.#.#
#.###.###.#.#.###.#
#.#...#...#.#.#...#
#.#.#####.#.#.###.#
#.#.#.....#.#.#...#
#########.#########


Room "D":

pMdMTSJDBKJSgScDScB
v2NMTBdMvCMpRdWFnMd
dRqSgtdpMNRNrMdpdpM
mMdpnmWmMNWwhQdMRVH
vSgSGKGvDksTpPD2jbM
pdTgVgGMpWbgMrMpb2n
PJSgTJsVCmWRpFprPnr
WmMDgHMD2qjQDsS2hdW
mMdNMJDHdkcNFDcJDnd
fndtpNMdJGMWmrpdWwg
WpMPMr9TGpbHrFMdNMp
FMKH9HFnrpkBMFSpwqN
d9cJNRtdpMHPBPDgpMW
pjmMrmpRJTDNWrPgcdm
dJtdjQBmWdtWrpvCdMG
btWbcNWmpdNMQDMQMdG
mWrmWrMPndNptKMpRJG
dWmWprpjWMhMtMdphWm
MHdKpvdMjbgTV2VSdMd

#########.#########
#.................#
###################
#.#...#...#.#.#...#
#.###.#.###.#.###.#
#.......#.#...#...#
###.###.#.###.#.#.#
#...#.....#.....#.#
###.#####.#.#####.#
..#.#.......#...#..
#.#.#######.#.#.###
#...#.........#...#
#######.#.#.#.#####
#.......#.#.#.....#
#.#.#.#.###.#####.#
#.#.#.#.#.......#.#
###.#.#.#.#.#.#.#.#
#...#.#.#.#.#.#.#.#
#########.#########


Room "f":

dSBbgM9dRhdgDTpdnpM
dTGmdpvTkdpdNpdJ2tr
dgNrWrdnrdKCrWMqCpm
pSq2trpvNPpQjmpWpMt
dMpMV2NMmrMmpWQsdMr
wsn9DnmrKVqVs2HdBPh
9DfjMwstpMGdMdpRsVC
MdMbTBRGWdWP2VHPgpm
pMSHbktQkqs2gdR2gpd
NdJSjpWMdFcMdJsDSpb
vcHMTSHpJHFgJ2nvC9j
bjMTgcBphdGMdbVdwsd
dpdcgHKCdSq2dKTSdRM
MfJhbSckgSVcTMbTcHp
bhdMjRhpMpc2JghMvJh
dpMgTfpM2JH9fDJ2pwB
MsTndjpSJjdjmrMbSMW
bSDqgTCMtMTgNwMFTMW
MdhdpSsTH9TSsSgsSMd

#########.#########
#.......#...#.#...#
#####.#####.#.#.###
#.#...#...#.#.#.#.#
#.#.#####.#.#.#.#.#
#.#...#.#.#.....#.#
#.###.#.#.###.#.#.#
#.............#...#
#.#########.#######
..#.#.#.........#..
###.#.#.#.###.###.#
#.......#...#.....#
#.#####.###.#.###.#
#.#.#...#...#...#.#
###.###.###.###.#.#
#.......#.#.#...#.#
#######.#.###.#.###
#.........#...#...#
#########.#########


Room "S":

dTcgSDcBRh9TJTJTgpM
pdH9CMpvkgHpKCrRDTH
WRgHWpnpFTgGpdMWPgp
rpMSGMGmKTdvVMdprRM
WpCpvSsGbgTgdpWbhPM
FSV2ndBrFTdbgfHQSVn
wpdSGdFsVBb2pdMQTpd
MdCMkNMpnFHRpMFsTDC
KcfgtQgSfVTHRsVSMWr
SNWdMpMTkgd9hRgJpWv
RtpPScDSkJgqTfMdpMp
MpMtdjmMNFCwpmpb2BW
MTgh9TN9tmFcBFVsdwH
RcJctpHrmrWmMPcDgTC
mdrdWRcjMpWFdMpKDnr
mdqCrpWRSndr9pMnMpd
m9HdmdHdMGpwVgSqd9B
pMbDfBpTnQsTMpdvShM
MgHMpdMTVkSgTsVSgSM

#########.#########
#.#.....#.....#.#.#
#.#####.#.#####.#.#
#.................#
#######.#######.###
#...#...#.#.#.#...#
###.#####.#.#.#####
#.#...#.....#.....#
#.#.#####.###.###.#
..#.......#.#...#..
#.###.###.#.#.#####
#.....#.......#...#
#.#########.###.###
#.#.#.............#
###.#####.###.#.#.#
#.#.......#.#.#.#.#
#.#.###.###.###.###
#...#...#.....#...#
#########.#########


Room "H":

pMnMdBdSD2cSTSpdMdC
WpvqdvCMjMrpDdMKkpr
rKCwgDHpJNmR2Tjb2Mr
rpfdMPpdjmrwJTgsSdm
WdPStmpMdsGbh9gM9dr
wtMdrKtmdpQVgqgShpr
dkpKsSGmrmvnpvpdpwt
pQSTSCrwkh92sB9sVpW
PNRJTsfTtMrdBKjpTJh
GWdMpdHpVtQcsSMdRqg
WmpSVgDTgqNvgcShdQC
pdMTgDkMpGQTnKMbDGW
9SgTBpwpRjvBPSdrdpW
rdSgsDJDHMDNvgnMpDN
dMSTShMmdMdPJnvTpdW
pdgSCdSjwNpmpwSTgCp
vTndsCpbcHWMdRSTnQC
McsDJfVhmbhRHPJpmdW
MhdHMpdgVfTsShwMKMd

#########.#########
#.#.#...#...#...#.#
#.#.#.#####.#.###.#
#.#...#.#.#...#...#
#.###.#.#.###.###.#
#.....#.#.#.....#.#
#####.#.#.#.#####.#
#.......#.....#.#.#
#.#####.#.#####.#.#
..#.......#.#.#.#..
###.#####.#.#.#.###
#...#.............#
#.#.#.#.#.###.#####
#.#.#.#.#...#.....#
#########.#.#.#####
#.#...#...#.#.....#
#.#.#######.#######
#.........#.......#
#########.#########


Room "C":

pdpDTgSgBWMpDMpbTcC
QVdMdSDgVsjMWpGrpdp
wnMnpRjdCMdmrprWQdM
dwnrWMdnrWQVsqsV2Sh
mMGQhMcNKGFgdQJDTdM
rdsGdShvTfNpMpmKSTh
QgcsgTBMdNKhWpMRMRd
WdNdpTsVTtRdP2ghbfn
WMhPSgDcgf2pQSDJGpM
hdTGbJGmbfDTkMdMKd9
9SgjpWmWrWQdQSJcDdm
FBpdDNmMrpQMQCdmPpm
pmKcNpWdkMQBmMdMWbt
phMWpdHdfdrmKT2BWMp
dg2jpMSJkCpFSdRjKJM
dMgnQJgtrdpfdpQgBPC
vgSqtmRhW9ckcHWbNpd
dJStmrFpWmpWQndmpdp
dHdhpMpMhrpHdMd2gVH

#########.#########
#.#...........#...#
#.#.#######.#####.#
#.......#.#.#.#.#.#
#.#.#####.###.#.#.#
#.#.#.#.#.....#...#
#.###.#.#.#####.###
#.#...............#
###.#.#.#.###.#.###
....#.#.#...#.#.#..
###.#.###.#.#.#.#.#
#...#.#...#.#.#.#.#
#.#.#######.###.#.#
#.#.#.........#.#.#
#.###.#.###.#.#.#.#
#...#.#.#...#.#.#.#
#####.#.#####.#.###
#.....#.#.....#...#
#########.#########


Room "2":

MgTSTSgndVgTDpdRpbM
pgSTgCMQMdTnrMtrb2d
dMBpdmWrMdpGFMF2VSM
Kgs2V2tmvVBmFTVd9Sp
RJgnbgsVJT2fVTMpmRB
MrpVhdJDjdBmRSMFsHW
pGRDTSNMbg2k2dMPgnp
bHWdRDhdMdSfTgf2nwn
MdHpHWbsTSgkJnKBPpd
ndMdpMpdgcpmdwMpdMb
mrFs2gnMJqJjRp9SdPG
wNdpM92ShpQJN9hd9jM
dmdGvtpTn9NrPkTs2gM
KsTsgjdS2tmrmQSTdRB
RTSBpTSgShWmdPTScHM
dpnPSgTCMdHFMQBR2gB
9TNpdCpKtpb2dpMKSCp
dMqgSVqDNrpbgDTMpwM
pgHMgTjpvkSsdKSTsTp

#########.#########
#.#.#.#.#.#.#.....#
#.#.#.#.#.#.###.###
#...#...#...#.#.#.#
#.#####.###.#.#.#.#
#...#...#...#.#...#
###.#.#####.#.#.###
#.......#...#.....#
#.#####.#.#######.#
..#.#.#...#.#.#.#..
###.#.###.#.#.#.#.#
#.........#.......#
#####.#.###.#######
#.....#.....#.....#
#.#.###.#.###.###.#
#.#.#...#.#.#...#.#
###.#.#####.#.###.#
#...#.#.........#.#
#########.#########


Room "c":

9SpdTgCpCFcTJcgcDTM
wBpdnMfJqNKMdwBdPJd
pvsDVgGMWFcSpdvpMmd
WdMpdMwdMpvJcHMdMpm
PqVTtrMp9dprwdFHm9h
mdpTsqjPsprKgdwJjWp
WMRSgqJhpMkMpdbVgfG
rvNMDjvDjpPdQV2pdjd
MdGM2dMVgskSVgp9STM
TShRgBpMcShpRSdPdp9
pgTjdsVSsJDsVJcscHW
dgTgTgDcJGwSpMPdwgH
pnpMTgHmrvJTcMQTDSB
pkNpMTBrpdNMVnPdFnW
MhFsDJkjdcfTBpFMWrW
bJtdNpMbTGQBPpPCrMW
WmwnpdSqdMmdQdmpPMr
rdpHdpdqBMGdNpqdQnm
pdSgsVSjvnvMwpvdMdM

#########.#########
#...........#.....#
#.###########.#####
#.#.............#.#
#.#.#.###.###.###.#
#.#.#.#...#.#.....#
#########.#.#####.#
#...............#.#
#.#.###.#.#.#.#.#.#
..#.#...#.#.#.#.#..
###.#.###.###.#####
#...#...#.#.......#
#.#######.#.#.###.#
#...#...#.#.#...#.#
#.###.#####.#.###.#
#.....#.....#...#.#
#.#########.#.###.#
#.........#.#.#...#
#########.#########


Room "V":

pgCMpdMpCwSgDTgpMbp
MptmrmrMrpCptRdpQ2M
rdVNrmrmWMfMPHdFjRM
FpdGWrmKGpmMWprWMqM
vTgtWw2SGvtFhQ2sSVM
dSJtWMdMWMGrMrMpRMp
MDHvNFjWmMkhFjPVsTH
pjdTVtdtwBrpQS2dMpM
pdnpDtM2CrwqVTC9jvt
tpGpdWMpvNMr9MdFdMQ
KCKsStK2CPk2sSTGR2t
dNpgSsTSsNWRSTMvqMd
dsndTgSTDGFGRgSMKgM
MgsDSDSDHrmKVSDTgSM
dpSjpHphdNvTgBPgTMd
KSTcTgTSg2JTdpKcDpW
RScjpCpJTSVTpdMGKgH
rpGRgsSHdRDJghpqdbM
MpHdpSTSVtdwgdpVgsd

#########.#########
#...#.........#...#
#.#####.#######.###
#.........#.#.#.#.#
#.#.###.###.#.#.#.#
#.#.#.....#...#.#.#
#########.###.#.#.#
#...#...#.#.#.....#
#.#.###.#.#.#.#####
..#.............#..
#.#.#####.#######.#
#.#.#...........#.#
#########.#.#.#.#.#
#.........#.#.#...#
#.#######.#.#.#.#.#
#.#.......#.#.#.#.#
###############.###
#.........#.......#
#########.#########


Room "k":

9n9MpdJgSsdMpMdcMbp
dQVT2T2nbcdrFjMrbjp
pjRSTgDhWpMtQgjQqDN
pMhdgS2CmpdQsgShpMm
FTSTSnRGWrP2M9Mbgdr
dMSgBvhKtwfMdPgsDMr
MScCwTSgGdFpF2gpvdM
pTHmdJgnWPfcfSTSpbM
dTSkJtdkVtrmFCdRJHM
gSTHpMpMpNmpMK2hMpP
dpgTSTNpDjFcSDTcJsj
PScJnM2JkCmWdfCWvcn
wBWrPgDGmrpPMWdPBWr
9hpWMdtrMQnFBmphpWm
pMdhpcGFpmWmrFJDMpr
R2CMpdWm9hWMWMWrMpN
mMtKqcGmrMtRsndFj9t
dMsgtrpmwnWpdfMm9Hr
dTgSjvMpMtvMdhMhwpM

#########.#########
#...#.....#.#...#.#
###.#####.#.#.###.#
#.....#.....#.#.#.#
#####.#####.#.#.#.#
#.....#.#...#.....#
#.###.#.#.###.###.#
#.#.............#.#
#.#####.###.#.#.#.#
....#.....#.#.#.#..
#######.###.###.###
#.........#...#...#
#####.#.#.###.#####
#.....#.#...#.....#
#.#.#.#.#.#.#.###.#
#.#.#.#.#.#.#...#.#
###.#####.#.#.#####
#...#.....#.#.....#
#########.#########


Room "P":

dTCMB9Td9Hdn9SDgcDd
pctpmWdbVMpWPdpdjMd
dNw2sGFjdcHKqMdMbpr
dHdTSVGMpr9pWMvk2pm
9gTgSgNrmFHMrPdQgMW
MbJDgStmFsdrQsTVTpW
pdMrMTs2VJdPh9STgMW
WpdjpM9JnFS2Mr9MRJh
QsMpsfhWwkTcDf2ShKM
kdp9ThdGpkBMrvgpRMR
rd2hMcSqnrWpQgDgqMm
PMRgcGdtpWQNvBFCPMr
FpdpHmpqpdrwBrpMPTN
WMDJcsCFSdFCdPSBPMp
FpdpmbjQBMGPMFCrPTB
WbnphwCWwMrFMpMdQpr
WMFgcJNFpdGQDcTBvBp
PBWRtMdFnptWdPCQBdp
dpMpwgMdM9HvpdMpwgh

#########.#########
#.....#...........#
#####.#####.#######
#.#.....#.....#.#.#
#.#####.###.###.#.#
#.#.#.........#...#
#.#.###.#.#####.#.#
#.#.#.#.#.......#.#
#.#.#.###.#.#.#.#.#
..#...#...#.#.#.#..
#.###.#.#.#.###.###
#.#.....#.#.#.....#
#.#####.#####.#####
#.#.......#.......#
###.#.#.###.#.#.#.#
#...#.#.#.#.#.#.#.#
#.#.#####.#.###.###
#.#.....#.....#...#
#########.#########


Room "t":

MdpTgJcTDHMgnRTpdpn
rWMBpdMptbMpmKnMWpW
rmdmrdpMQjpmFdPjKtr
WmWPjKNKsnrWmdW9prW
wVsGMpKnpmWrFsjWMvt
pnMmvGdkHwfHr9dPNMt
dFqtdmMWdMmRV2MdwDt
vNdFs2GrWvfVSDpdgHm
pGMNpSqkqSqTdpMSgSN
gjMpbTGdp9fcgcgBbJf
MSsgN9qcdpmKCdMdMpm
McgTtpdmMDqCwTsSMpN
dGbc2MpkBdrQJSJDcBm
djMKTp9hmbjWPpWpWmW
pgDcJcfnMrRtPBFCrWm
MDGWmWmPnprmpdrmWrW
bNpmWrdmpMNPcMWmdWr
WQBmdQBFdphMPMpwnMr
MpMpMhpKTBMTVSTpMpH

#########.#########
#...#.#.#.........#
###.#.#.###.#######
#.#.#.#...#.....#.#
#.#.#.#.###.#####.#
#.........#.....#.#
#########.###.###.#
#.......#.#.....#.#
#######.#.#.#.###.#
....#.....#.#.#.#..
#.#.#.###.#.###.###
#.#...#.........#.#
###.#.#####.#.#.#.#
#.#.#.#.#...#.#...#
#.#.###.###.#.#.#.#
#...#.......#.#.#.#
#.#.###.#####.###.#
#.#.#...#.....#...#
#########.#########


Room "Q":

M9dpBMBMgVSDdpMRgMp
mWMptMWMRSTVchrmRdW
wGmMWrQHpdnd2BFV2Tj
pNWmrWFgpMWdpWmMbgM
pf2hrWPdpNvfhPhWFTM
dVBpmrmdMWdqpFShFdp
pMtw2sGKGmpPdPgS2Br
wJscnMsCrmQHRqMbMvG
dHMpKndNvfsTNQDqSdp
BpsJSsgG9H9dMdpMp9g
FJMdMgJkqcqTJSMdmKB
WdpBMdNmrdFCMRpWrdm
rRcf2cGpFnpPD2c2sfj
dMpd9tpbNdprQCQTBQn
dDTSHrRNPdwGpMFMdmW
djdndtrWvdRqJpKSMmr
McJNdhrQJprWFDJSpWr
pHMPDJtpFBWrWmPcpMm
dgSHMdMpjrdpMpdKpMh

#########.#########
#.#...#.......#.#.#
#.###.#.#######.#.#
#.#.#.....#...#...#
#.#.###.#####.#.###
#.#.#.#.#.#.#.#.#.#
#.#.#.#.#.#.#.#.#.#
#.#.#.#.#.........#
#.#.#.#.###.###.###
..#...........#....
#.#####.###.###.###
#.#.......#...#...#
#####.#.#.#.###.#.#
#.....#.#.#...#.#.#
#.###.#####.###.###
#.#.......#...#...#
#.###.#.###.#####.#
#...#.#...#.....#.#
#########.#########


Room "F":

9SpMpnMRThpdbMRn9gB
mMprdWFjdpNWrRjMQpd
mWmvktQpWd2NQhdMm9d
rwNdMvVDsMpqVdWrPHd
mMvkSCpNpMdFSgkhFgG
KGRHpVBKfHwqSMdbsdM
pGpMTJ2nWMTtRdMqgSd
MQnpdHMsGdMfkSDqSnp
PjmrdpJgNWdGKnmvpQh
kdMmQdpdVkD2MpKMpqg
PTShmp9cTNPcJTcJBvd
QTnMkqhPdrWmPpMdKgC
PCpMtr9fpdrmQSgTSBW
WrbTHdrdpSGdFTcDBdp
rmrbDgfJnMNMfCMrQDp
mMdWpMtWpMNptFprWPC
WbTtdcHFDpM9jPBdrpm
rpbGdjptPCMkMdpdQMW
KMdMdgSHdPMwTgSjdMh

#########.#########
#.....#...#.#...#.#
#####.#.###.###.#.#
#...#.#.#.....#.#.#
###.#.#.###.###.#.#
#.#.....#.......#.#
#.###.#.#####.###.#
#.#...#...#.......#
#.#.#.#.#.#.#.#####
..#.#.#.#...#......
#.###.#.###.#.#.###
#.#...#...#.#.#...#
#####.#.###.#####.#
#.....#...#...#...#
#.###.###.#.#.#####
#.#.....#.#.#.....#
#.#.###.#####.#####
#.#.#.......#.....#
#########.#########


Room "h":

pJTcTdbpMsCRDcdRM9d
pdMwCMGdndGrMpMPg2d
wSsBWMwnWpmFgpWFpbM
MpS2GmdtKVtFgMQVSjp
WdpBWvTVBMqhMpFdpMG
KVJ2fBpdwCvJhFhbh9j
pMjbGvV2TtMkpr92ShM
KJBmMpdpCrMW92VMd9H
MjwHpWrdNrmrFM9gjFC
BpBMwGmRsksVfTsSpMK
WdNFc2qNpkTCdM9JDTB
rp2hFdrQpQBQTqhpMdp
PSJgHptmMtrFdwCRgkn
PCMpgSNdbHWPSCWPdMp
mMRTSJGMpbNPCrQkcDB
PdM9BpMmMhMdMdWrWrW
FCdpKJSsDdRgSprdWdm
pdvTSjMdVBWd9MKMpdt
MTgSgTVSgkVs2TgTgdp

#########.#########
#.....#...#.#.....#
#####.###.#.#.#####
#...#.#.#...#.#...#
#.#.#.#.###.#.#.###
#.#.#.#.#.......#.#
#.#.#.#.###.#.###.#
#.#.........#...#.#
#.#.###.#.#######.#
..#.#...#.....#....
#######.#####.#.###
#...........#.#...#
#########.#####.###
#.....#.....#.#...#
#####.#######.#####
#.........#.#...#.#
###.###.#.#.#.###.#
#...#...#.........#
#########.#########


Room "w":

RpMdCdMRghMbTSpbMpd
mMrpNmrQgMrWRMdG9sG
mWFT2jWrbpFjKDMWrdp
wNmbpb2HrptdnvDhPHd
MtQHpmbdQMKnmpFTsMr
MmQdvGmRsMdk2tQTSgj
rPhdpmWm9dMPpwhpbTn
wkTHvVNFfdPjM9pmQpM
RGRgTJtmpdPShvSk2TB
jMp9DjvGdGFMdMdNbMK
dDJHpdcfTGQcqfTfsdp
MpWdTDtmMfHWdKMKMdm
QJGp9NrQBFMPcDn9Djm
WdMvHdprMQMmWpWrmbh
WdgTgJSh9qCmdbqjwVC
dpDJDfdMWdrwCrmdRMd
9TjprWdksdM9NWQqspM
pdTgGvnrdbprdWmPgTh
MTSThdjMKqpdphpvSgM

#########.#########
#.........#.......#
###.###.###.###.###
#.#.#.#.#.#...#.#.#
#.#.#.###.#.#####.#
#.....#.#.........#
#####.#.#.#########
#.#...............#
#.#######.###.#.#.#
..#.......#...#.#..
#.#####.#.#######.#
#.#.....#.#.#...#.#
#.#.#.###.#.#.###.#
#.#.#...#.#.....#.#
#####.#####.#####.#
#.......#.#.#...#.#
#.###.###.#.#.#.###
#...#...#.....#...#
#########.#########"""


input2 = """Room "T":

92tt9
2929t
TTt2T
ttt29
99t9t

##.##
##..#
..#..
#...#
##.##


Room "t":

t9tt9
9t2tt
t9t9t
tt22t
9tt29

##.##
##..#
..#..
#..##
##.##


Room "9":

92229
ttt9t
t2ttt
t9t29
9tt9t

##.##
###.#
..#..
#.###
##.##


Room "2":

92299
222t2
222t2
9t222
29229

##.##
#..##
..#..
##..#
##.##"""





import os
import shutil
import sys
import time
from collections import deque

# Assumes `input` (or `input2`) is defined above this point
input = input.split("\n\n\n")

recursive = {}
mundane = {}

for I in input:
    I = I.split("\n\n")
    name = I[0][6]
    recursive[name] = I[1].split("\n")
    mundane[name] = I[2].split("\n")

small_grid = {
    (True,True,True,True,True,True)       :  ((0+1,1+1),(1+1,0+1),(1+1,1+1),(1+1,2+1),(2+1,1+1),(0,2),(2,0),(4,2),(2,4)),
    (True,True,False,True,False,False)    :  ((0+1,1+1),(1+1,0+1),(1+1,1+1),(2+1,1+1),(0,2),(2,0),(4,2)),
    (False,False,False,True,True,True)    :  ((1+1,0+1),(1+1,1+1),(1+1,2+1),(2+1,1+1),(2,0),(4,2),(2,4)),
    (False,True,True,False,False,True)    :  ((0+1,1+1),(1+1,1+1),(1+1,2+1),(2+1,1+1),(0,2),(4,2),(2,4)),
    (True,False,True,False,True,False)    :  ((0+1,1+1),(1+1,0+1),(1+1,1+1),(1+1,2+1),(0,2),(2,0),(2,4)),
    (False,True,False,False,False,False)  :  ((0+1,1+1),(1+1,1+1),(2+1,1+1),(0,2),(4,2)),
    (False,False,False,False,True,False)  :  ((1+1,0+1),(1+1,1+1),(1+1,2+1),(2,0),(2,4)),
    (True,False,False,False,False,False)  :  ((0+1,1+1),(1+1,0+1),(1+1,1+1),(0,2),(2,0)),
    (False,False,True,False,False,False)  :  ((0+1,1+1),(1+1,1+1),(1+1,2+1),(0,2),(2,4)),
    (False,False,False,True,False,False)  :  ((1+1,0+1),(1+1,1+1),(2+1,1+1),(2,0),(4,2)),
    (False,False,False,False,False,True)  :  ((1+1,2+1),(1+1,1+1),(2+1,1+1),(4,2),(2,4)),
    (True,False,False,False,False,True)   :  ((0+1,0+1),(0+1,1+1),(1+1,0+1),(1+1,2+1),(2+1,1+1),(2+1,2+1),(0,2),(2,0),(4,2),(2,4)),
    (False,False,True,True,False,False)   :  ((0+1,1+1),(0+1,2+1),(1+1,0+1),(1+1,2+1),(2+1,0+1),(2+1,1+1),(0,2),(2,0),(4,2),(2,4)),
    (False,False,False,False,False,False) :  ()
}

path_to_index = {
    (10, 11, 12, 7, 2)   : 0,
    (2, 7, 12, 11, 10)   : 0,
    (10, 11, 6, 7, 2)    : 0,
    (2, 7, 6, 11, 10)    : 0,
    (2, 7, 12, 17, 22)   : 1,
    (22, 17, 12, 7, 2)   : 1,
    (2, 7, 12, 13, 14)   : 2,
    (14, 13, 12, 7, 2)   : 2,
    (2, 7, 8, 13, 14)    : 2,
    (14, 13, 8, 7, 2)    : 2,
    (10, 11, 12, 17, 22) : 3,
    (22, 17, 12, 11, 10) : 3,
    (22, 17, 16, 11, 10) : 3,
    (10, 11, 16, 17, 22) : 3,
    (10, 11, 12, 13, 14) : 4,
    (14, 13, 12, 11, 10) : 4,
    (22, 17, 12, 13, 14) : 5,
    (14, 13, 12, 17, 22) : 5,
    (22, 17, 18, 13, 14) : 5,
    (14, 13, 18, 17, 22) : 5,
}

connects = {}
costs = {}


# ================= CLI VISUALIZATION ENGINE =================
if os.name == "nt":
    os.system("")

BASE_STEP_DELAY = 0.008
BASE_WAVE_DELAY = 0.12
BASE_ROOM_DELAY = 0.18

MIN_STEP_DELAY  = 0.0
MIN_WAVE_DELAY  = 0.01
MIN_ROOM_DELAY  = 0.02

speed_mult = 1.0
SPEED_ACCEL_PER_ROOM = 1.45
SPEED_ACCEL_PER_STEP = 1.015
MAX_SPEED_MULT       = 500.0


def reset_speed():
    global speed_mult
    speed_mult = 1.0


def current_delays():
    step_d = max(MIN_STEP_DELAY, BASE_STEP_DELAY / speed_mult)
    wave_d = max(MIN_WAVE_DELAY, BASE_WAVE_DELAY / speed_mult)
    room_d = max(MIN_ROOM_DELAY, BASE_ROOM_DELAY / speed_mult)
    return step_d, wave_d, room_d


RESET      = "\033[0m"
BOLD       = "\033[1m"
DIM        = "\033[2m"
CYAN       = "\033[96m"
GREEN      = "\033[92m"
YELLOW     = "\033[93m"
BLUE       = "\033[38;5;39m"
PATH_STYLE = "\033[1;97;44m"
RED        = "\033[91m"
GRAY       = "\033[90m"

LEFT_AREA_WIDTH = 19 * 5 + 5

BANK_COLS = 4
BANK_ROWS = 10
CELL_W = 8
SLOT_H = 6
BANK_WIDTH = BANK_COLS * CELL_W + 3

OLD_BANK_START_COL = LEFT_AREA_WIDTH + 1
NEW_BANK_START_COL = OLD_BANK_START_COL + BANK_WIDTH + 1

old_bank_slots = [None] * (BANK_ROWS * BANK_COLS)
new_bank_slots = [None] * (BANK_ROWS * BANK_COLS)


def has_enough_width():
    return shutil.get_terminal_size((0, 0)).columns >= LEFT_AREA_WIDTH


def make_concise_5x5(connect):
    grid = [["#"] * 5 for _ in range(5)]
    for x, y in small_grid[connect]:
        grid[x][y] = "."
    return ["".join(r) for r in grid]


def _build_bank_panel(out, start_col, title, slots, accent_color, clear_to_eol=False):
    term_rows = shutil.get_terminal_size((180, 105)).lines
    visible_bank_rows = min(BANK_ROWS, max(1, (term_rows - 3) // SLOT_H))
    eol = "\033[K" if clear_to_eol else ""

    header_txt = f"| {title}"[:BANK_WIDTH].ljust(BANK_WIDTH)
    sep_txt = f"|{'=' * (BANK_WIDTH - 1)}"
    out.append(f"\033[1;{start_col}H{BOLD}{accent_color}{header_txt}{RESET}{eol}")
    out.append(f"\033[2;{start_col}H{BOLD}{accent_color}{sep_txt}{RESET}{eol}")

    for br in range(visible_bank_rows):
        base_r = 3 + br * SLOT_H
        for line_offset in range(SLOT_H):
            out.append(f"\033[{base_r + line_offset};{start_col}H{accent_color}|{' ' * (BANK_WIDTH - 1)}{RESET}{eol}")

        for bc in range(BANK_COLS):
            idx = br * BANK_COLS + bc
            col_pos = start_col + 2 + bc * CELL_W
            slot = slots[idx]
            if slot is None:
                out.append(f"\033[{base_r};{col_pos}H{DIM}[{idx + 1:02d}]{RESET}")
                for r in range(5):
                    out.append(f"\033[{base_r + 1 + r};{col_pos}H{GRAY}·····{RESET}")
            else:
                rname, mini = slot
                out.append(f"\033[{base_r};{col_pos}H{BOLD}{accent_color}Room {rname}{RESET}")
                for r in range(5):
                    colored_row = mini[r].replace(".", f"{accent_color}.{RESET}").replace("#", f"{GRAY}#{RESET}")
                    out.append(f"\033[{base_r + 1 + r};{col_pos}H{colored_row}")


def render_right_banks(old_label="OLD (NONE)", new_label="NEW [LEVEL 0]"):
    if not has_enough_width():
        return

    out = []
    _build_bank_panel(out, OLD_BANK_START_COL, old_label, old_bank_slots, YELLOW, clear_to_eol=False)
    _build_bank_panel(out, NEW_BANK_START_COL, new_label, new_bank_slots, GREEN, clear_to_eol=True)

    sys.stdout.write("".join(out))
    sys.stdout.flush()


def render_left_stage(stage_title, room_name, grid, visited_set=None, frontier_set=None,
                      path_set=None, start_pt=None, status_lines=None, mini_5x5=None):
    if not has_enough_width():
        return

    visited_set = visited_set or set()
    frontier_set = frontier_set or set()
    path_set = path_set or set()
    status_lines = status_lines or []

    left_max_w = LEFT_AREA_WIDTH - 1
    term_rows = shutil.get_terminal_size((180, 105)).lines
    left_max_h = max(19, term_rows - 4)

    rows = len(grid)
    cols = len(grid[0])

    step_r = max(1, (rows + left_max_h - 1) // left_max_h)
    step_c = max(1, (cols + left_max_w - 1) // left_max_w)

    def write_left_line(row_num, text):
        blank = " " * LEFT_AREA_WIDTH
        return f"\033[{row_num};1H{blank}\033[{row_num};1H{text}"

    out = []
    scale_note = f" {DIM}(1:{step_r}){RESET}" if (step_r > 1 or step_c > 1) else ""
    speed_badge = f" | {CYAN}Speed: {speed_mult:.2f}x{RESET}"
    out.append(write_left_line(1, f"{BOLD}{YELLOW}{stage_title}{RESET} | {BOLD}Room \"{room_name}\"{RESET} ({rows}x{cols}){scale_note}{speed_badge}"))
    out.append(write_left_line(2, f"{DIM}{RED}S{DIM}=Start {BOLD}{CYAN}o{DIM}=Queue {BLUE}·{DIM}=Visited {PATH_STYLE}*{RESET}{DIM}=Blue Path{RESET}"))

    cur_row = 3
    for r in range(0, rows, step_r):
        row_chars = []
        for c in range(0, cols, step_c):
            pt = (r, c)
            if start_pt == pt:
                row_chars.append(f"{BOLD}{RED}S{RESET}")
            elif pt in path_set:
                row_chars.append(f"{PATH_STYLE}*{RESET}")
            elif pt in frontier_set:
                row_chars.append(f"{BOLD}{CYAN}o{RESET}")
            elif pt in visited_set:
                row_chars.append(f"{BLUE}·{RESET}")
            elif grid[r][c] == "#":
                row_chars.append(f"{GRAY}#{RESET}")
            else:
                row_chars.append(".")
        out.append(write_left_line(cur_row, "".join(row_chars)))
        cur_row += 1

    remaining_rows = term_rows - cur_row
    if mini_5x5 is not None and remaining_rows >= 5:
        for i in range(5):
            left_txt = status_lines[i] if i < len(status_lines) else ""
            combined = f"{left_txt}\033[{cur_row};72H{BOLD}5x5:{RESET} {GREEN}{mini_5x5[i]}{RESET}"
            out.append(write_left_line(cur_row, combined))
            cur_row += 1
    else:
        for sline in status_lines:
            if cur_row < term_rows:
                out.append(write_left_line(cur_row, sline))
                cur_row += 1

    while cur_row < term_rows:
        out.append(write_left_line(cur_row, ""))
        cur_row += 1

    sys.stdout.write("".join(out))
    sys.stdout.flush()


def Bfs(grid, recur, mul, stage_title="", room_name=""):
    global speed_mult
    rows = len(grid)
    cols = len(grid[0])
    T = (0, cols // 2)
    L = (rows // 2, 0)
    B = (rows - 1, cols // 2)
    R = (rows // 2, cols - 1)
    traversal = {
        T: (L, B, R),
        L: (B, R),
        B: (R,)
    }
    door_names = {T: "T", L: "L", B: "B", R: "R"}

    if has_enough_width() and speed_mult < 20:
        _, wave_d, _ = current_delays()
        render_left_stage(
            stage_title, room_name, grid,
            status_lines=[f"{BOLD}Step 1:{RESET} Loaded big mundane grid ({rows}x{cols}). Starting 3 BFS waves..."]
        )
        time.sleep(wave_d)

    connect = []
    cost = []
    wave_num = 0
    all_room_paths = set()

    for start in traversal:
        wave_num += 1
        targets_str = ", ".join(door_names[e] for e in traversal[start])
        distance = [-1 for I in range(cols * rows)]
        visited = [False for I in range(cols * rows)]
        parent = [I for I in range(cols * rows)]

        distance[start[0] * cols + start[1]] = 0
        visited[start[0] * cols + start[1]] = True
        queue = deque()
        queue.append(start)

        visited_coords = {start}
        directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]
        step_count = 0

        while queue:
            layer_size = len(queue)
            step_count += 1
            render_stride = max(1, int(speed_mult // 4))

            if has_enough_width() and (step_count % render_stride == 0):
                step_d, _, _ = current_delays()
                frontier_coords = set(queue)
                render_left_stage(
                    stage_title, room_name, grid,
                    visited_set=visited_coords,
                    frontier_set=frontier_coords,
                    path_set=all_room_paths,
                    start_pt=start,
                    status_lines=[
                        f"{BOLD}Step 2 (BFS {wave_num}/3):{RESET} From {RED}{door_names[start]}{RESET} -> [{targets_str}] | Queue: {layer_size}"
                    ]
                )
                if step_d > 0:
                    time.sleep(step_d)
            speed_mult = min(MAX_SPEED_MULT, speed_mult * SPEED_ACCEL_PER_STEP)

            for _ in range(layer_size):
                current = queue.popleft()
                i, j = current
                index = i * cols + j

                for dirX, dirY in directions:
                    I, J = i + dirX, j + dirY
                    if not (0 <= I < rows and 0 <= J < cols) or grid[I][J] == "#":
                        continue
                    idx = I * cols + J
                    if not visited[idx]:
                        visited[idx] = True
                        distance[idx] = distance[index] + 1
                        parent[idx] = index
                        queue.append((I, J))
                        visited_coords.add((I, J))

        path_coords = set()
        wave_costs = []
        for end in traversal[start]:
            index = end[0] * cols + end[1]
            connect.append(visited[index])

            if visited[index] and has_enough_width():
                cur = index
                last_idx = start[0] * cols + start[1]
                while cur != last_idx:
                    path_coords.add((cur // cols, cur % cols))
                    cur = parent[cur]
                path_coords.add(start)

            if mul == 1:
                cost.append(distance[index])
                wave_costs.append(distance[index])
                continue

            if not visited[index]:
                cost.append(-1)
                wave_costs.append(-1)
                continue

            current = end[0] * cols + end[1]
            last = start[0] * cols + start[1]
            Rdistance = 0
            while current != last:
                l = []
                for I in range(mul):
                    largeX, largeY = current // cols, current % cols
                    smallX, smallY = largeX // mul, largeY // mul
                    disX, disY = largeX % mul, largeY % mul
                    move_index = disX * mul + disY
                    l.append(move_index)
                    current = parent[current]

                l = tuple(l)
                move = path_to_index[l]
                room = recur[smallX][smallY]
                Rdistance += costs[room][move]

            num_rooms = (distance[index] + 1) // mul
            Rdistance += num_rooms - 1
            cost.append(Rdistance)
            wave_costs.append(Rdistance)

        all_room_paths.update(path_coords)

        if has_enough_width() and speed_mult < 100:
            _, wave_d, _ = current_delays()
            render_left_stage(
                stage_title, room_name, grid,
                visited_set=visited_coords,
                path_set=all_room_paths,
                start_pt=start,
                status_lines=[
                    f"{BOLD}Step 2 (BFS {wave_num}/3 Done):{RESET} From {door_names[start]} -> [{targets_str}] | Cost: {YELLOW}{wave_costs}{RESET}"
                ]
            )
            time.sleep(wave_d)

    return tuple(connect), cost, all_room_paths


def make_mundane(room):
    recur = recursive[room]
    rows = len(recur)
    cols = len(recur[0])
    grid = [["#"] * (cols * 5) for _ in range(rows * 5)]
    for i in range(rows):
        for j in range(cols):
            room = recur[i][j]
            connect = connects[room]
            dots = small_grid[connect]
            I, J = i * 5, j * 5
            for dotX, dotY in dots:
                grid[I + dotX][J + dotY] = "."
    return grid


def main():
    global speed_mult
    ui_enabled = has_enough_width()
    if ui_enabled:
        sys.stdout.write("\033[?1049h\033[?25l\033[2J\033[H")
        sys.stdout.flush()

    final_T_grid = []
    final_T_paths = set()

    try:
        room_order = list(mundane.keys())

        # Level 0: Old bank is empty, New bank fills in real time
        reset_speed()
        old_bank_slots[:] = [None] * (BANK_ROWS * BANK_COLS)
        new_bank_slots[:] = [None] * (BANK_ROWS * BANK_COLS)
        render_right_banks("OLD BANK [NONE]", "NEW BANK [LEVEL 0]")

        for idx, room in enumerate(room_order):
            grid = mundane[room]
            stage = "LEVEL 0 (Base)"
            connect, cost, room_paths = Bfs(grid, None, 1, stage_title=stage, room_name=room)
            connects[room] = connect
            costs[room] = cost

            if has_enough_width():
                _, _, room_d = current_delays()
                mini = make_concise_5x5(connect)
                render_left_stage(
                    stage, room, grid,
                    path_set=room_paths,
                    status_lines=[
                        f"{BOLD}Connectivity:{RESET} {CYAN}{connect}{RESET}",
                        f"{BOLD}Costs:       {RESET} {YELLOW}{cost}{RESET}",
                        f"{BOLD}Action:      {RESET} Placed compressed 5x5 in NEW bank slot #{idx + 1}"
                    ],
                    mini_5x5=mini
                )
                if idx < len(new_bank_slots):
                    new_bank_slots[idx] = (room, mini)
                render_right_banks("OLD BANK [NONE]", "NEW BANK [LEVEL 0]")
                time.sleep(room_d)
                speed_mult = min(MAX_SPEED_MULT, speed_mult * SPEED_ACCEL_PER_ROOM)

        reset_speed()

        # Recursions 1..9: Old bank holds previous level, New bank fills in real time
        for recursion in range(9):
            reset_speed()
            old_bank_slots[:] = list(new_bank_slots)
            new_bank_slots[:] = [None] * (BANK_ROWS * BANK_COLS)

            prev_label = "OLD BANK [LEVEL 0]" if recursion == 0 else f"OLD BANK [REC {recursion}/9]"
            curr_label = f"NEW BANK [REC {recursion + 1}/9]"
            level_str = f"RECURSION {recursion + 1}/9"
            render_right_banks(prev_label, curr_label)

            new_connects = {}
            new_costs = {}

            for idx, room in enumerate(room_order):
                mundane[room] = make_mundane(room)
                connect, cost, room_paths = Bfs(
                    mundane[room], recursive[room], 5,
                    stage_title=level_str, room_name=room
                )
                new_connects[room] = connect
                new_costs[room] = cost

                if room == "T":
                    final_T_grid = mundane[room]
                    final_T_paths = room_paths

                if has_enough_width():
                    _, _, room_d = current_delays()
                    mini = make_concise_5x5(connect)
                    render_left_stage(
                        level_str, room, mundane[room],
                        path_set=room_paths,
                        status_lines=[
                            f"{BOLD}Connectivity:{RESET} {CYAN}{connect}{RESET}",
                            f"{BOLD}Costs:       {RESET} {YELLOW}{cost}{RESET}",
                            f"{BOLD}Action:      {RESET} Placed compressed 5x5 in NEW bank slot #{idx + 1}"
                        ],
                        mini_5x5=mini
                    )
                    if idx < len(new_bank_slots):
                        new_bank_slots[idx] = (room, mini)
                    render_right_banks(prev_label, curr_label)
                    time.sleep(room_d)
                    speed_mult = min(MAX_SPEED_MULT, speed_mult * SPEED_ACCEL_PER_ROOM)

            connects.clear()
            connects.update(new_connects)
            costs.clear()
            costs.update(new_costs)
            reset_speed()

    finally:
        if ui_enabled:
            sys.stdout.write("\033[?25h\033[?1049l")
            sys.stdout.flush()

    if final_T_grid:
        for r, row in enumerate(final_T_grid):
            line = []
            for c, ch in enumerate(row):
                if (r, c) in final_T_paths:
                    line.append(f"{PATH_STYLE}*{RESET}")
                elif ch == "#":
                    line.append(f"{GRAY}#{RESET}")
                else:
                    line.append(".")
            print("".join(line))


if __name__ == "__main__":
    main()