> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 创建视频（CreateVideo）

<div class="node-meta"><code>CreateVideo</code><span>video</span><span>角色：视频处理</span><span class="star">★ 常用节点</span></div>

Create Video 节点将一系列图像合并为视频。您可以设置以每秒帧数为单位的播放速度，可选地添加音频，并选择生成视频的压缩格式、位深度和色彩空间。

## 参数

| 参数                | 类型         | 默认 / 范围             | 说明                                                                                  |
| ----------------- | ---------- | ------------------- | ----------------------------------------------------------------------------------- |
| `images`          | IMAGE · 图像 | —（连线输入）             | IMAGE 张量批次，可一次处理多张。                                                                 |
| `fps`             | FLOAT      | 1.0 \~ 120.0，步长 1.0 | 每秒帧数，决定视频播放速度与时长。                                                                   |
| `audio`（选填）       | AUDIO · 音频 | —（连线输入）             | AUDIO 波形数据。                                                                         |
| `bit_depth`（选填）   | COMBO      | auto、8、10           | `"auto"` 对 sRGB 使用 8 位，对 HDR 和 HDR PQ 使用 10 位。显式的 8 位和 10 位选择与色彩空间无关。（默认值：`"auto"`） |
| `color_space`（选填） | COMBO      | sRGB、HDR、HDR PQ     | 输入图像的色彩空间。HDR 选择 BT.2020/HLG，HDR PQ 选择 BT.2020/PQ。（默认值：`"sRGB"`）                    |
| `codec`（选填）       | COMBO      | none、auto、h264、av1  | 可选地立即对视频进行编码。`"none"` 会将图像保留为张量形式；`"auto"` 使用 H.264。（默认值：`"none"`）                  |

## 输出

| 输出    | 类型    | 说明 |
| ----- | ----- | -- |
| VIDEO | VIDEO | 视频 |

## 怎么接

- **上游**：LoadImage / VAEDecode
- **下游**：SaveVideo
- **接线**：把逐帧 IMAGE（VAEDecode 的结果或图像批次）接到 `images`，设好 `fps`，输出 VIDEO 交给 SaveVideo（或 SaveWEBM）；需要音轨就先把音频接进 `audio` 口。

## 使用案例

把 IMAGE 批次合成视频。`images` 接解码出来的多帧，`fps` 决定播放速度。

时长算法：`length ÷ fps`。25 帧配 24fps 约 1 秒，81 帧配 16fps 约 5 秒。

`audio` 可选，接 `LoadAudio` 可以合成带声音的视频；不接就是纯画面。输出 VIDEO 交给 `SaveVideo` 落盘。

## 端口与连线示意

![CreateVideo 端口与连线示意](/svg/CreateVideo.svg)

## 同类节点

[ConcatenateVideo](/nodes/07/ConcatenateVideo.md) · [帧插值](/nodes/07/FrameInterpolate.md) · [获取视频元素](/nodes/07/GetVideoComponents.md) · [加载视频](/nodes/07/LoadVideo.md) · [保存视频](/nodes/07/SaveVideo.md) · [保存WEBM](/nodes/07/SaveWEBM.md) · \[视频切片]\(/nodes/07/Video Slice) · [采样视频帧](/nodes/07/VideoFrameSample.md) · [加载视频（来自文件夹）](/nodes/07/LoadVideoDataSetFromFolder.md) · [加载视频-文本（来自文件夹）](/nodes/07/LoadVideoTextDataSetFromFolder.md) · [裁剪视频](/nodes/07/VideoCrop.md) · [修剪视频（高级）](/nodes/07/VideoTrim.md)
