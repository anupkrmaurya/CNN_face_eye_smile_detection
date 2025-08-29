import cv2

face_cascade = cv2.CascadeClassifier("./model/haarcascade_frontalface_default.xml")
eye_cascade = cv2.CascadeClassifier("./model/haarcascade_eye.xml")
smile_cascade = cv2.CascadeClassifier("./model/haarcascade_smile.xml")

cam=cv2.VideoCapture(0)

while True:
    ret, frame=cam.read()
    
    gray=cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
    
    faces=face_cascade.detectMultiScale(gray,1.1,7)
    
    for(x,y,w,h) in faces:
        cv2.rectangle(frame,(x,y),(x+w,y+h),(0,255,0),2)
        
        roi_gray=gray[y:y+h,x:x+w]
        roi_color=frame[y:y+h,x:x+w]
        
        eyes=eye_cascade.detectMultiScale(roi_gray,1.1,10)
        if len(eyes)>0:
             cv2.putText(frame,"Eye opened",(x,y-30),cv2.FONT_HERSHEY_SIMPLEX,0.5,(0,255,0),1)
        else:
            cv2.putText(frame,"Eye closed",(x,y-30),cv2.FONT_HERSHEY_SIMPLEX,0.5,(0,255,0),1)
            
        smiles= smile_cascade.detectMultiScale(roi_gray,1.1,10)
        if len(smiles)>0:
            cv2.putText(frame,"Smiling",(x,y-50),cv2.FONT_HERSHEY_SIMPLEX,0.5,(0,255,0),1)
        else:
            cv2.putText(frame,"Not Smiling",(x,y-50),cv2.FONT_HERSHEY_SIMPLEX,0.5,(0,255,0),1)
            
            
        
        cv2.putText(frame,"Face Detected",(x,y-10),cv2.FONT_HERSHEY_SIMPLEX,0.5,(0,255,0),1)
        


        cv2.imshow("Face Detection", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cam.release()
cv2.destroyAllWindows()