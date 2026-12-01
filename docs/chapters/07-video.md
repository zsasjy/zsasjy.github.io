---
title: "07 视频"
description: "第 07 章 视频：20 个节点"
---

视频在 ComfyUI 里就是「带时间维度的图像批次」：加载时拆帧，生成时按帧数约束采样，输出时组帧编码。真正容易踩坑的是显存与帧数——长视频务必用 frame_load_cap 限流。

## 关联工作流

### 图像转视频（Wan 类模型）

![图像转视频（Wan 类模型）](/svg/wf-video.svg)

<p class="figcap">视频链路多两步：用 WanImageToVideo 把参考图 + 提示词打包成带帧维度的 latent，采样后逐帧解码，再由 CreateVideo 组帧、SaveVideo 编码。帧数要满足模型的 4n+1 约束。</p>

## 本章节点分布

| 分类 | 中文名 | 节点数 |
| --- | --- | --- |
| `video` | 视频 | 13 |
| `image/video` | 图像 · 视频帧 | 2 |
| `video/batch` | 视频 · 批次 | 2 |
| `video/transform` | 视频 · 变速与裁切 | 2 |
| `video/preprocessors` | 视频 · 预处理 | 1 |

## 节点清单

### 视频

<span class="catpath">`video` · 13 个</span>

| 节点 | 角色 | 参数 | 输出 |
| --- | --- | --- | --- |
| [ConcatenateVideo](/nodes/07/ConcatenateVideo) ★<br/><code>ConcatenateVideo</code> | 视频处理 | 3 | VIDEO |
| [创建视频](/nodes/07/CreateVideo) ★<br/><code>CreateVideo</code> | 视频处理 | 6 | VIDEO |
| [帧插值](/nodes/07/FrameInterpolate) ★<br/><code>FrameInterpolate</code> | 图像处理 | 3 | IMAGE |
| [获取视频元素](/nodes/07/GetVideoComponents) ★<br/><code>GetVideoComponents</code> | 图像处理 | 1 | IMAGE / AUDIO / FLOAT / COMBO / COMBO |
| [加载视频](/nodes/07/LoadVideo) ★<br/><code>LoadVideo</code> | 视频处理 | 1 | VIDEO |
| [加载视频（来自文件夹）](/nodes/07/LoadVideoDataSetFromFolder)<br/><code>LoadVideoDataSetFromFolder</code> | 视频处理 | 1 | VIDEO |
| [加载视频-文本（来自文件夹）](/nodes/07/LoadVideoTextDataSetFromFolder)<br/><code>LoadVideoTextDataSetFromFolder</code> | 视频处理 | 1 | VIDEO / STRING |
| [保存视频](/nodes/07/SaveVideo) ★<br/><code>SaveVideo</code> | 输出落盘 | 4 | VIDEO |
| [保存WEBM](/nodes/07/SaveWEBM) ★<br/><code>SaveWEBM</code> | 输出落盘 | 5 | IMAGE |
| [视频切片](/nodes/07/Video Slice) ★<br/><code>Video Slice</code> | 视频处理 | 4 | VIDEO |
| [裁剪视频](/nodes/07/VideoCrop)<br/><code>VideoCrop</code> | 输出落盘 | 2 | VIDEO |
| [采样视频帧](/nodes/07/VideoFrameSample) ★<br/><code>VideoFrameSample</code> | 视频处理 | 4 | VIDEO |
| [修剪视频（高级）](/nodes/07/VideoTrim)<br/><code>VideoTrim</code> | 输出落盘 | 3 | VIDEO |

### 图像 · 视频帧

<span class="catpath">`image/video` · 2 个</span>

| 节点 | 角色 | 参数 | 输出 |
| --- | --- | --- | --- |
| [WanDancerPadKeyframes](/nodes/07/WanDancerPadKeyframes)<br/><code>WanDancerPadKeyframes</code> | 图像处理 | 4 | IMAGE / MASK / AUDIO |
| [WanDancerPadKeyframesList](/nodes/07/WanDancerPadKeyframesList)<br/><code>WanDancerPadKeyframesList</code> | 图像处理 | 4 | IMAGE / MASK / AUDIO |

### 视频 · 批次

<span class="catpath">`video/batch` · 2 个</span>

| 节点 | 角色 | 参数 | 输出 |
| --- | --- | --- | --- |
| [打乱视频列表](/nodes/07/ShuffleVideoDataset)<br/><code>ShuffleVideoDataset</code> | 视频处理 | 2 | VIDEO |
| [打乱视频-文本对](/nodes/07/ShuffleVideoTextDataset)<br/><code>ShuffleVideoTextDataset</code> | 视频处理 | 3 | VIDEO / STRING |

### 视频 · 变速与裁切

<span class="catpath">`video/transform` · 2 个</span>

| 节点 | 角色 | 参数 | 输出 |
| --- | --- | --- | --- |
| [裁剪视频（时间随机）](/nodes/07/VideoRandomTemporalCrop)<br/><code>VideoRandomTemporalCrop</code> | 视频处理 | 3 | VIDEO |
| [裁剪视频（时间）](/nodes/07/VideoTemporalCrop)<br/><code>VideoTemporalCrop</code> | 视频处理 | 3 | VIDEO |

### 视频 · 预处理

<span class="catpath">`video/preprocessors` · 1 个</span>

| 节点 | 角色 | 参数 | 输出 |
| --- | --- | --- | --- |
| [LTXV预处理](/nodes/07/LTXVPreprocess)<br/><code>LTXVPreprocess</code> | 图像处理 | 2 | IMAGE |

