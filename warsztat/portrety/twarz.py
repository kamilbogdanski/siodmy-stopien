# ożywianie portretu wymyślonej postaci (LivePortrait, MIT): z jednego obrazu robi kilka ułożeń ust i powiek do dialogów w grze
import sys,json,numpy as np,cv2,torch,os
sys.path.insert(0,'/tmp/lp/kod'); torch.set_num_threads(int(os.environ.get('TH','2')))
import src.live_portrait_wrapper as L
from src.config.inference_config import InferenceConfig
from src.utils.camera import get_rotation_matrix
W='/tmp/lp/wagi/liveportrait/'
c=InferenceConfig(flag_force_cpu=True,flag_use_half_precision=False,models_config='/tmp/lp/kod/src/config/models.yaml',checkpoint_F=W+'base_models/appearance_feature_extractor.pth',checkpoint_M=W+'base_models/motion_extractor.pth',checkpoint_G=W+'base_models/spade_generator.pth',checkpoint_W=W+'base_models/warping_module.pth',checkpoint_S=W+'retargeting_models/stitching_retargeting_module.pth')
w=L.LivePortraitWrapper(c)
def wyraz(oczy=0,brwi=0,usta=0,eee=0,uuu=0,usmiech=0,px=0,py=0):
    d=torch.zeros(1,21,3)
    def a(i,k,v): d[0,i,k]+=v
    if px>0: a(11,0,px*.0007); a(15,0,px*.001)
    else: a(11,0,px*.001); a(15,0,px*.0007)
    a(11,1,-py*.001); a(15,1,-py*.001); oc=oczy-py/2
    a(11,1,-oc*.001); a(13,1,oc*.0003); a(15,1,-oc*.001); a(16,1,oc*.0003); a(1,1,-oc*.00025); a(2,1,oc*.00025)
    if brwi>0: a(1,1,brwi*.001); a(2,1,-brwi*.001)
    else: a(1,0,-brwi*.001); a(2,0,brwi*.001); a(1,1,brwi*.0003); a(2,1,-brwi*.0003)
    a(19,1,usta*.001); a(19,2,usta*.0001); a(17,1,-usta*.0001)
    a(20,2,-eee*.001); a(20,1,-eee*.001); a(14,1,-eee*.001)
    a(14,1,uuu*.001); a(3,1,-uuu*.0005); a(7,1,-uuu*.0005); a(17,2,-uuu*.0005)
    for i,k,v in((20,1,-.01),(14,1,-.02),(17,1,.0065),(17,2,.003),(13,1,-.00275),(16,1,-.00275),(3,1,-.0035),(7,1,-.0035)): a(i,k,usmiech*v)
    return d
class Twarz:
    def __init__(s,im,cx,cy,bok):
        """im: BGR, środek i bok kwadratu z twarzą"""
        s.im=im; s.M=np.array([[512/bok,0,256-cx*512/bok],[0,512/bok,256-cy*512/bok]],np.float32); s.bok=bok
        k=cv2.warpAffine(im,s.M,(512,512),flags=cv2.INTER_AREA if bok>512 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
        I=w.prepare_source(k[...,::-1].copy()); s.k=w.get_kp_info(I); s.f=w.extract_feature_3d(I); s.xs=w.transform_keypoint(s.k); s.R=get_rotation_matrix(s.k['pitch'],s.k['yaw'],s.k['roll'])
    def klatka(s,p=0,y=0,r=0,**e):
        k=s.k; R=get_rotation_matrix(k['pitch']+p,k['yaw']+y,k['roll']+r); x=k['scale'][...,None]*(k['kp']@R+k['exp']+wyraz(**e)); x[:,:,:2]+=k['t'][:,None,:2]
        x=w.stitching(s.xs,x); return w.parse_output(w.warp_decode(s.f,s.xs,x)['out'])[0][...,::-1].copy()   # 512, BGR
