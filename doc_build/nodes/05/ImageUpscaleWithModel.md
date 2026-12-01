> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 使用模型放大图像（ImageUpscaleWithModel）

<div class="node-meta"><code>ImageUpscaleWithModel</code><span>image/upscaling</span><span>角色：图像处理</span><span class="star">★ 常用节点</span></div>

此节点专为使用指定的放大模型对图像进行放大而设计。它通过将图像调整至合适设备、优化内存使用，并以分块方式应用放大模型来高效管理放大过程，从而防止潜在的内存溢出错误。

## 参数

| 参数              | 类型            | 默认 / 范围 | 说明                     |
| --------------- | ------------- | ------- | ---------------------- |
| `upscale_model` | UPSCALE_MODEL | —（连线输入） | —                      |
| `image`         | IMAGE · 图像    | —（连线输入） | RGB 图像输入；尺寸不一致会被缩放或裁切。 |

## 输出

| 输出    | 类型    | 说明 |
| ----- | ----- | -- |
| IMAGE | IMAGE | 图像 |

## 怎么接

- **上游**：LoadImage / VAEDecode / 上一个图像节点
- **下游**：VAEEncode / SaveImage / 下一个图像节点
- **接线**：接在 LoadImage 或 VAEDecode 之后，处理结果再交给 VAEEncode（重绘）、SaveImage（出图）或下一个图像节点；这类节点可以任意串联成处理流水线。

## 使用案例

用 ESRGAN 这类放大模型做像素级超分。`upscale_model` 接 `UpscaleModelLoader` 的输出，`image` 接解码后的图。

和潜空间放大相比：它更快、更锐，但**不会产生新的细节**，本质是纹理增强。

4x 模型输出会非常大，后面通常接一个 `ImageScale` 缩回目标尺寸，否则存图可能几十 MB。

## 端口与连线示意

![ImageUpscaleWithModel 端口与连线示意](/svg/ImageUpscaleWithModel.svg)

## 同类节点

[缩放图像](/nodes/05/ImageScale.md) · [缩放图像（比例）](/nodes/05/ImageScaleBy.md) · [缩放图像（像素）](/nodes/05/ImageScaleToTotalPixels.md) · [图像缩放到最大尺寸](/nodes/05/ImageScaleToMaxDimension.md)
