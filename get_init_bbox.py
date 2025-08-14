import cv2

from utils import get_init_bbox_from_video

if __name__ == "__main__":
    video_path = "/Users/josephgu/Downloads/5.mp4"
    init_bbox = get_init_bbox_from_video(video_path=video_path)
    print(init_bbox)