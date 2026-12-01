> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 空Latent图像（EmptyLatentImage）

<div class="node-meta"><code>EmptyLatentImage</code><span>model/latent</span><span>角色：潜空间创建</span><span class="star">★ 常用节点</span></div>

`EmptyLatentImage` 节点用于生成具有指定尺寸和批次大小的空白潜空间表示。该节点是在潜空间中生成或操作图像的基础步骤，为后续的图像合成或修改过程提供起点。

## 参数

| 参数           | 类型  | 默认 / 范围          | 说明                                           |
| ------------ | --- | ---------------- | -------------------------------------------- |
| `width`      | INT | 16 \~ 16384，步长 8 | 像素。必须为 8 的倍数（SD1.5 512、SDXL 1024、Flux 1024）。 |
| `height`     | INT | 16 \~ 16384，步长 8 | 像素。必须为 8 的倍数，非正方形建议保持总像素与原模型训练分辨率一致。         |
| `batch_size` | INT | 1 \~ 4096        | 一次生成的图片数量，显存占用线性增长。                          |

## 输出

| 输出  | 类型     | 说明  |
| --- | ------ | --- |
| 潜空间 | LATENT | 潜空间 |

## 怎么接

- **上游**：—
- **下游**：VAEDecode / 下一段采样
- **接线**：直接接 KSampler（或 SamplerCustom）的 `latent_image`，宽高就是最终出图分辨率；要批量出图就调 `batch_size`，想换比例就改宽高而不是后期裁剪。

## 使用案例

文生图的画布。`width` / `height` 取 64 的整数倍，`batch_size` 是一次出几张。

尺寸建议贴着模型的训练分辨率：SD1.5 用 512\~768，SDXL 用 1024。超太多会得到重复肢体。

`batch_size` 大于 1 时，一次采样出多张图，显存按倍数涨，8G 卡建议保持 1。

## 端口与连线示意

![EmptyLatentImage 端口与连线示意](/svg/EmptyLatentImage.svg)

## 实战提示

- 宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。
- 批量出图显存占用线性增长，爆显存时优先降 batch 而不是降分辨率。

## 同类节点

[合成Latent](/nodes/04/LatentComposite.md) · [合成Latent遮罩](/nodes/04/LatentCompositeMasked.md) · [缩放Latent](/nodes/04/LatentUpscale.md) · [缩放Latent（比例）](/nodes/04/LatentUpscaleBy.md) · [加载Latent](/nodes/04/LoadLatent.md) · [保存Latent](/nodes/04/SaveLatent.md) · [设置Latent噪波遮罩](/nodes/04/SetLatentNoiseMask.md) · [VAE解码](/nodes/04/VAEDecode.md) · [VAE解码（分块）](/nodes/04/VAEDecodeTiled.md) · [VAE编码](/nodes/04/VAEEncode.md) · [VAE编码（局部重绘）](/nodes/04/VAEEncodeForInpaint.md) · [空Latent音频](/nodes/04/EmptyLatentAudio.md)
