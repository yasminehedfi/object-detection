import cv2

def find_available_cameras():
    available_cameras = []
    for index in range(10):  # Checking for the first 10 devices
        cap = cv2.VideoCapture(index)
        if cap.isOpened():
            available_cameras.append(index)
            cap.release()  # Release the capture after checking
    return available_cameras

def main():
    cameras = find_available_cameras()
    if cameras:
        print(f"Available cameras found at indices: {cameras}")
    else:
        print("No cameras found!")

if __name__ == "__main__":
    main()
import cv2

def find_available_cameras():
    available_cameras = []
    for index in range(10):  # Checking for the first 10 devices
        cap = cv2.VideoCapture(index)
        if cap.isOpened():
            available_cameras.append(index)
            cap.release()  # Release the capture after checking
    return available_cameras

def main():
    cameras = find_available_cameras()
    if cameras:
        print(f"Available cameras found at indices: {cameras}")
    else:
        print("No cameras found!")

if __name__ == "__main__":
    main()

