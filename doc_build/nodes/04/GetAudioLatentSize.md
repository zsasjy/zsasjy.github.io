> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 获取音频潜空间尺寸（GetAudioLatentSize）

<div class="node-meta"><code>GetAudioLatentSize</code><span>model/latent</span><span>角色：数值读取</span></div>

读取音频 LATENT 的采样率、时长与通道，用于音频链路的动态参数。

## 参数

| 参数       | 类型           | 默认 / 范围 | 说明      |
| -------- | ------------ | ------- | ------- |
| `latent` | LATENT · 潜空间 | —（连线输入） | LATENT。 |

## 输出

| 输出             | 类型  | 说明 |
| -------------- | --- | -- |
| length         | INT | 整数 |
| audio_channels | INT | 整数 |
| batch_size     | INT | 整数 |

## 怎么接

- **上游**：EmptyLatentImage / VAEEncode / KSampler
- **下游**：任何 INT 参数口
- **接线**：输出的是数值，可接到任何同类型参数口（右键参数 →「转换为输入」）；常用来把图像尺寸、视频帧数动态传给下游，避免手改参数。

## 使用案例

从 `latent` 开始填就能跑起来。典型接法：`EmptyLatentImage` → 本节点 → `任何 INT 参数口`。输出类型是 INT，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![GetAudioLatentSize 端口与连线示意](/svg/GetAudioLatentSize.svg)

## 同类节点

[空Latent图像](/nodes/04/EmptyLatentImage.md) · [合成Latent](/nodes/04/LatentComposite.md) · [合成Latent遮罩](/nodes/04/LatentCompositeMasked.md) · [缩放Latent](/nodes/04/LatentUpscale.md) · [缩放Latent（比例）](/nodes/04/LatentUpscaleBy.md) · [加载Latent](/nodes/04/LoadLatent.md) · [保存Latent](/nodes/04/SaveLatent.md) · [设置Latent噪波遮罩](/nodes/04/SetLatentNoiseMask.md) · [VAE解码](/nodes/04/VAEDecode.md) · [VAE解码（分块）](/nodes/04/VAEDecodeTiled.md) · [VAE编码](/nodes/04/VAEEncode.md) · [VAE编码（局部重绘）](/nodes/04/VAEEncodeForInpaint.md)
