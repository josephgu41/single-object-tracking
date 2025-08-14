from modelscope.utils.cv.image_utils import show_video_tracking_result
from modelscope.outputs import OutputKeys
from modelscope.pipelines import pipeline
from modelscope.utils.constant import Tasks
from utils import custom_show_video_tracking_result, transfer_avi_to_mp4

device = "cuda:5"
model_path = "/nasPublic/faithful-llm/cv_vitb_video-single-object-tracking_ostrack"
video_path = "./videos/5.mp4"
result_video_name = "./results/5" # 无后缀

video_single_object_tracking = pipeline(Tasks.video_single_object_tracking, model=model_path, device=device)
init_bbox = [276, 174, 333, 260] # the initial object bounding box in the first frame [x1, y1, x2, y2]
result = video_single_object_tracking((video_path, init_bbox))
custom_show_video_tracking_result(video_in_path=video_path, bboxes=result[OutputKeys.BOXES], video_save_path=f"{result_video_name}.avi", text="Door", color=(0, 255, 0))
# show_video_tracking_result(video_path, result[OutputKeys.BOXES], f"{result_video_name}.avi")
transfer_avi_to_mp4(input_file=f"{result_video_name}.avi", output_file=f"{result_video_name}.mp4")
# print("result is : ", result[OutputKeys.BOXES])