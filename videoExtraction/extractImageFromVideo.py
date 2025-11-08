import cv2
# from time import sleep

video = cv2.VideoCapture('video.mp4')

if not video.isOpened():
    print("Erreur d'ouverture")
    
total_frames = int(video.get(cv2.CAP_PROP_FRAME_COUNT))
print("Nombre total de frames dans la vidéo :", total_frames)
print("Nombre d'images par seconde :", video.get(cv2.CAP_PROP_FPS))

for frame in range(total_frames):
    video.set(cv2.CAP_PROP_POS_FRAMES, frame)
    
    success, image = video.read()
    # sleep(15)
    
    if success:
        cv2.imshow('Video', image)
        cv2.imwrite(f'image_{frame}.png', image)
    
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

video.release()
cv2.destroyAllWindows()