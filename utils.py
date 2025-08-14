import cv2
import ffmpeg

def custom_show_video_tracking_result(
    video_in_path,
    bboxes,
    video_save_path,
    color=(0, 0, 255),  # BGR 颜色，默认为红色
    text="Tracking",     # 要显示的文字
    font_scale=0.7,      # 文字大小
    font_thickness=2,  # 文字粗细
    text_offset=10     # 文字距离上边框的像素距离
):
    """
    一个自定义的视频跟踪结果显示函数。

    参数:
    - video_in_path: 输入视频的路径。
    - bboxes: 包含每一帧边界框坐标的列表。
    - video_save_path: 保存结果视频的路径。
    - color: BGR格式的元组，用于定义边框颜色。
    - text: 显示在边框上方的文字。
    - font_scale: 文字的缩放因子。
    - font_thickness: 文字的粗细。
    - text_offset: 文字相对于边框顶部的垂直偏移量。
    """
    cap = cv2.VideoCapture(video_in_path)
    if not cap.isOpened():
        raise Exception(f"错误：无法打开视频文件 {video_in_path}")

    # 获取视频的基本信息
    fps = cap.get(cv2.CAP_PROP_FPS)
    size = (int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)), int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT)))
    fourcc = cv2.VideoWriter_fourcc('M', 'J', 'P', 'G')
    video_writer = cv2.VideoWriter(video_save_path, fourcc, fps, size, True)

    frame_idx = 0
    while True:
        success, frame = cap.read()
        if not success:
            break  # 视频帧读取完毕或发生错误

        if frame_idx < len(bboxes):
            box = bboxes[frame_idx]
            # 确保坐标是整数类型
            pt1 = (int(box[0]), int(box[1]))
            pt2 = (int(box[2]), int(box[3]))

            # 1. 绘制自定义颜色的边框
            cv2.rectangle(frame, pt1, pt2, color, 3) # 边框粗细设为3

            # 2. 在边框上方绘制文字
            # 设置文字位置
            text_position = (pt1[0], pt1[1] - text_offset)
            cv2.putText(
                frame,
                text,
                text_position,
                cv2.FONT_HERSHEY_SIMPLEX, # 字体
                font_scale,
                color, # 文字颜色与边框一致
                font_thickness
            )

        video_writer.write(frame)
        frame_idx += 1

    print(f"跟踪结果已保存至: {video_save_path}")
    video_writer.release()
    cap.release()


def get_init_bbox_from_video(video_path):
    """
    从视频的第一帧通过手动选择来获取初始边界框。
    """
    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        print(f"错误: 无法打开视频 {video_path}")
        return None

    success, frame = cap.read()
    if not success:
        print("错误: 无法读取视频的第一帧。")
        return None

    print("\n请在弹出的窗口中用鼠标拖拽来选择目标区域，然后按 'Enter' 或 '空格键' 确认。")
    print("按 'c' 键可以取消选择并退出。")

    # selectROI 会返回一个 (x, y, w, h) 格式的元组
    bbox_coords = cv2.selectROI("选择初始目标", frame, fromCenter=False, showCrosshair=True)
    cv2.destroyAllWindows()
    cap.release()

    if bbox_coords and sum(bbox_coords) > 0:
        x, y, w, h = bbox_coords
        # 将 (x, y, w, h) 格式转换为 [x1, y1, x2, y2] 格式
        init_bbox = [x, y, x + w, y + h]
        print(f"选择的初始 BBox 坐标为: {init_bbox}")
        return init_bbox
    else:
        print("未选择有效的区域。")
        return None

def transfer_avi_to_mp4(input_file, output_file):
    try:
        (
            ffmpeg
            .input(input_file)
            .output(output_file)
            .run()
        )
        print(f"'{input_file}' 已成功转换为 '{output_file}'")
    except ffmpeg.Error as e:
        print("转换失败：")
        print(e.stderr.decode())


if __name__ == "__main__":
    init_bbox = get_init_bbox_from_video(video_path="./videos/1.mp4")
    print(init_bbox)