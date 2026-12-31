from hum import *
import cv2
for n in('old_caucasian_female','middleage_caucasian_male','young_caucasian_female','middleage_african_male','old_caucasian_male'):
    f=cat('skins',n)['material']['diffuse']; g=cv2.imread(A+'textures/'+f,0).astype(np.float32)/255; h,w=g.shape; r=cv2.GaussianBlur(np.random.rand(h,w).astype(np.float32),(0,0),1.1)-.5
    cv2.imwrite(A+'textures/h_'+f.replace('.jpg','.png'),(np.clip(.5+(g-cv2.GaussianBlur(g,(0,0),9))*2.6+r*.3,0,1)*255).astype(np.uint8))
