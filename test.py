from modelscope.utils.cv.image_utils import show_video_tracking_result
from modelscope.outputs import OutputKeys
from modelscope.pipelines import pipeline
from modelscope.utils.constant import Tasks
from utils import transfer_avi_to_mp4

device = "cuda:5"
model_path = "/nasPublic/faithful-llm/cv_vitb_video-single-object-tracking_ostrack"
output_path = "./tracking_result" # 无需视频后缀名

video_single_object_tracking = pipeline(task=Tasks.video_single_object_tracking, model=model_path, device=device)
video_path = "https://modelscope.oss-cn-beijing.aliyuncs.com/test/videos/dog.avi"
init_bbox = [414, 343, 514, 449] # the initial object bounding box in the first frame [x1, y1, x2, y2]
result = video_single_object_tracking((video_path, init_bbox))
show_video_tracking_result(video_path, result[OutputKeys.BOXES], f"{output_path}.avi")
transfer_avi_to_mp4(input_file=f"{output_path}.avi", output_file=f"{output_path}.mp4")

print("result is : ", result[OutputKeys.BOXES])