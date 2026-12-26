import sys,cv2,numpy as np,onnxruntime as o,glob,os
s=o.InferenceSession('mdl/isnet.onnx');n=s.get_inputs()[0].name
def mask(im):
    x=cv2.resize(im,(1024,1024)).astype(np.float32)/255;x=(x-.5)/1.0
    y=s.run(None,{n:x.transpose(2,0,1)[None]})[0][0,0];y=(y-y.min())/(y.max()-y.min()+1e-6);return cv2.resize(y,im.shape[1::-1])
for f in sys.argv[1:]:
    im=cv2.imread(f'ph/{f}.jpg')[...,::-1];m=mask(im);cv2.imwrite(f'ph/{f}.png',np.dstack([im[...,::-1],(m*255).astype(np.uint8)]))
