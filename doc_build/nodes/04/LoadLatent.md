> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 加载Latent（LoadLatent）

<div class="node-meta"><code>LoadLatent</code><span>model/latent</span><span>角色：潜空间创建</span><span class="star">★ 常用节点</span></div>

LoadLatent 节点从输入目录中的 .latent 文件加载先前保存的潜在表示。它会从所选文件中读取潜在张量数据，并在返回潜在数据以供其他节点使用之前应用必要的缩放调整。

## 参数

| 参数       | 类型    | 默认 / 范围      | 说明                                                                                                        |
| -------- | ----- | ------------ | --------------------------------------------------------------------------------------------------------- |
| `latent` | COMBO | 文件/选项（运行时列出） | 返回从所选文件加载的潜在表示数据，作为浮点张量。如果文件不包含 `latent_format_version_0` 标记，则张量在返回前会按 1/0.18215 缩放；包含该标记的文件则按其存储的缩放比例返回。 |

## 输出

| 输出  | 类型     | 说明  |
| --- | ------ | --- |
| 潜空间 | LATENT | 潜空间 |

## 怎么接

- **上游**：—
- **下游**：VAEDecode / 下一段采样
- **接线**：直接接 KSampler（或 SamplerCustom）的 `latent_image`，宽高就是最终出图分辨率；要批量出图就调 `batch_size`，想换比例就改宽高而不是后期裁剪。

## 使用案例

属于「潜空间创建」类节点，向下游提供潜空间数据，通常进采样器或解码器。从 `latent`（文件/选项（运行时列出）） 开始填就能跑起来。输出通常接 `VAEDecode`。输出类型是 LATENT，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![LoadLatent 端口与连线示意](/svg/LoadLatent.svg)

## 同类节点

[空Latent图像](/nodes/04/EmptyLatentImage.md) · [合成Latent](/nodes/04/LatentComposite.md) · [合成Latent遮罩](/nodes/04/LatentCompositeMasked.md) · [缩放Latent](/nodes/04/LatentUpscale.md) · [缩放Latent（比例）](/nodes/04/LatentUpscaleBy.md) · [保存Latent](/nodes/04/SaveLatent.md) · [设置Latent噪波遮罩](/nodes/04/SetLatentNoiseMask.md) · [VAE解码](/nodes/04/VAEDecode.md) · [VAE解码（分块）](/nodes/04/VAEDecodeTiled.md) · [VAE编码](/nodes/04/VAEEncode.md) · [VAE编码（局部重绘）](/nodes/04/VAEEncodeForInpaint.md) · [空Latent音频](/nodes/04/EmptyLatentAudio.md)
