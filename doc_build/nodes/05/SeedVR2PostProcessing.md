> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 后处理 SeedVR2 输出（SeedVR2PostProcessing）

<div class="node-meta"><code>SeedVR2PostProcessing</code><span>image/post-processors</span><span>角色：图像处理</span></div>

此节点将生成的图像与原始缩放图像对齐，并应用可选的颜色校正。它接收 SeedVR2 放大过程的输出，并调整其以匹配原始参考图像的颜色和尺寸。

## 参数

| 参数                        | 类型         | 默认 / 范围                | 说明                                                                                                                                  |
| ------------------------- | ---------- | ---------------------- | ----------------------------------------------------------------------------------------------------------------------------------- |
| `images`                  | IMAGE · 图像 | —（连线输入）                | 对齐并经过颜色校正的图像。                                                                                                                       |
| `original_resized_images` | IMAGE · 图像 | —（连线输入）                | 预处理前的原始缩放图像，用作参考。                                                                                                                   |
| `color_correction_method` | COMBO      | lab、wavelet、adain、none | 将生成图像颜色匹配到原始图像的方法。lab：在 CIELAB 空间中传递颜色，保留细节（最忠实）。wavelet：传递低频颜色，保留放大后的高频细节。adain：匹配每通道均值/标准差（最快，全局色调）。none：跳过颜色传递（仅几何对齐）。（默认："lab"） |

## 输出

| 输出     | 类型    | 说明 |
| ------ | ----- | -- |
| images | IMAGE | 图像 |

## 怎么接

- **上游**：LoadImage / VAEDecode
- **下游**：VAEEncode / SaveImage / 下一个图像节点
- **接线**：接在 LoadImage 或 VAEDecode 之后，处理结果再交给 VAEEncode（重绘）、SaveImage（出图）或下一个图像节点；这类节点可以任意串联成处理流水线。

## 使用案例

属于「图像处理」类节点，向下游提供图像数据。从 `images`、`original_resized_images`、`color_correction_method`（lab） 开始填就能跑起来。典型接法：`LoadImage` → 本节点 → `VAEEncode`。输出类型是 IMAGE，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![SeedVR2PostProcessing 端口与连线示意](/svg/SeedVR2PostProcessing.svg)
