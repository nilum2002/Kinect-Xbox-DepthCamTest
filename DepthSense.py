import cv2

cap = cv2.VideoCapture(cv2.CAP_OPENNI2)

if not cap.isOpened():
    print("Kinect not detected")
    exit()

while True:
    ret, depth = cap.read(cv2.CAP_OPENNI_DEPTH_MAP)
    ret, rgb = cap.read(cv2.CAP_OPENNI_BGR_IMAGE)

    if not ret:
        continue

    depth_vis = cv2.normalize(depth, None, 0, 255, cv2.NORM_MINMAX)
    depth_vis = depth_vis.astype('uint8')

    cv2.imshow("RGB", rgb)
    cv2.imshow("Depth", depth_vis)

    if cv2.waitKey(1) == 27:
        break
