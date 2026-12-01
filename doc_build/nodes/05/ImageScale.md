> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 缩放图像（ImageScale）

<div class="node-meta"><code>ImageScale</code><span>image/upscaling</span><span>角色：图像处理</span><span class="star">★ 常用节点</span></div>

ImageScale 节点专为将图像调整至特定尺寸而设计，提供多种放大方法选择以及裁剪调整后图像的功能。它抽象了图像放大与裁剪的复杂性，通过用户自定义参数提供直观的界面来修改图像尺寸。

## 参数

| 参数               | 类型         | 默认 / 范围                                    | 说明                                           |
| ---------------- | ---------- | ------------------------------------------ | -------------------------------------------- |
| `image`          | IMAGE · 图像 | —（连线输入）                                    | RGB 图像输入；尺寸不一致会被缩放或裁切。                       |
| `upscale_method` | COMBO      | nearest-exact、bilinear、area、bicubic …共 5 项 | nearest-exact 最快、lanczos 最锐、bicubic 最均衡。     |
| `width`          | INT        | 0 \~ 16384                                 | 像素。必须为 8 的倍数（SD1.5 512、SDXL 1024、Flux 1024）。 |
| `height`         | INT        | 0 \~ 16384                                 | 像素。必须为 8 的倍数，非正方形建议保持总像素与原模型训练分辨率一致。         |
| `crop`           | COMBO      | disabled、center                            | disabled 拉伸变形；center 居中裁切保持比例。               |

## 输出

| 输出 | 类型    | 说明 |
| -- | ----- | -- |
| 图像 | IMAGE | 图像 |

## 怎么接

- **上游**：LoadImage / VAEDecode
- **下游**：VAEEncode / SaveImage / 下一个图像节点
- **接线**：接在 LoadImage 或 VAEDecode 之后，处理结果再交给 VAEEncode（重绘）、SaveImage（出图）或下一个图像节点；这类节点可以任意串联成处理流水线。

## 使用案例

像素级缩放。常用于两件事：把输入图统一到模型要求的尺寸，以及把放大后的巨图缩回目标分辨率。

`upscale_method` 里 `lanczos` 缩小时最锐利，`area` 缩小最平滑但偏软。缩小优先用 `lanczos`。

它不增加细节，只是重采样 —— 想要细节要接 `ImageUpscaleWithModel` 或二轮采样。

## 端口与连线示意

![ImageScale 端口与连线示意](/svg/ImageScale.svg)

## 实战提示

- 宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。

## 同类节点

[缩放图像（比例）](/nodes/05/ImageScaleBy.md) · [缩放图像（像素）](/nodes/05/ImageScaleToTotalPixels.md) · [使用模型放大图像](/nodes/05/ImageUpscaleWithModel.md) · [图像缩放到最大尺寸](/nodes/05/ImageScaleToMaxDimension.md)
