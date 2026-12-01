> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 创建 SCAIL-2 彩色掩码（SCAIL2ColoredMask）

<div class="node-meta"><code>SCAIL2ColoredMask</code><span>model/conditioning/wan/scail</span><span>角色：图像处理</span></div>

此节点将 SAM3 跟踪数据渲染为彩色遮罩，供 WanSCAILToVideo 节点使用。它处理来自驱动姿态视频的跟踪数据，并可选择处理参考图像，为两个输出中的每个被跟踪人物分配一致的颜色。

## 参数

| 参数                   | 类型                   | 默认 / 范围                 | 说明         |
| -------------------- | -------------------- | ----------------------- | ---------- |
| `driving_track_data` | SAM3_TRACK_DATA      | —（连线输入）                 | —          |
| `object_indices`     | STRING               | 文本                      | —          |
| `sort_by`            | COMBO                | none、left_to_right、area | —          |
| `replacement_mode`   | BOOLEAN · 布尔         | true / false            | 匹配后写入的新文本。 |
| `ref_track_data`（选填） | SAM3_TRACK_DATA,MASK | —（连线输入）                 | —          |

## 输出

| 输出                   | 类型    | 说明 |
| -------------------- | ----- | -- |
| pose_video_mask      | IMAGE | 图像 |
| reference_image_mask | IMAGE | 图像 |

## 怎么接

- **上游**：LoadImage / VAEDecode / 上一个图像节点
- **下游**：VAEEncode / SaveImage / 下一个图像节点
- **接线**：接在 LoadImage 或 VAEDecode 之后，处理结果再交给 VAEEncode（重绘）、SaveImage（出图）或下一个图像节点；这类节点可以任意串联成处理流水线。

## 使用案例

属于「图像处理」类节点，向下游提供图像数据。从 `driving_track_data`、`object_indices`（文本）、`sort_by`（left_to_right） 开始填就能跑起来。典型接法：`LoadImage` → 本节点 → `VAEEncode`。输出类型是 IMAGE，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![SCAIL2ColoredMask 端口与连线示意](/svg/SCAIL2ColoredMask.svg)

## 同类节点

[WanSCAILToVideo](/nodes/03/WanSCAILToVideo.md)
