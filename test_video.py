import cv2

video = cv2.VideoCapture("uploads/test.mp4")

count = 0

while True:

    success, frame = video.read()

    if not success:
        break

    if count % 60 == 0:
        cv2.imwrite(
            f"uploads/frame_{count}.jpg",
            frame
        )

    count += 1

video.release()

print("Frames extracted successfully")