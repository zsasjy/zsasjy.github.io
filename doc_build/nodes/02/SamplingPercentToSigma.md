> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 采样比到Sigma（SamplingPercentToSigma）

<div class="node-meta"><code>SamplingPercentToSigma</code><span>model/sampling/sigmas</span><span>角色：数值读取</span></div>

使用所选模型的采样设置，将采样百分比转换为对应的 sigma 值。它会把介于 0.0 和 1.0 之间的百分比映射到模型的噪声调度上，并且可以选择在两个端点处返回模型真实的最大或最小 sigma 值。

## 参数

| 参数                    | 类型           | 默认 / 范围              | 说明                                                       |
| --------------------- | ------------ | -------------------- | -------------------------------------------------------- |
| `model`               | MODEL · 扩散模型 | —（连线输入）              | 扩散模型（UNet/DiT）。通常来自 CheckpointLoaderSimple 或 UNETLoader。 |
| `sampling_percent`    | FLOAT        | 0.0 \~ 1.0，步长 0.0001 | 由 SamplerCustom 输出的采样封装。                                 |
| `return_actual_sigma` | BOOLEAN · 布尔 | true / false         | —                                                        |

## 输出

| 输出          | 类型    | 说明 |
| ----------- | ----- | -- |
| sigma_value | FLOAT | 浮点 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：任何 INT 参数口
- **接线**：输出的是数值，可接到任何同类型参数口（右键参数 →「转换为输入」）；常用来把图像尺寸、视频帧数动态传给下游，避免手改参数。

## 使用案例

从 `model`、`sampling_percent`（0.0）、`return_actual_sigma`（False） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `任何 INT 参数口`。输出类型是 FLOAT，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![SamplingPercentToSigma 端口与连线示意](/svg/SamplingPercentToSigma.svg)

## 同类节点

[翻转Sigma](/nodes/02/FlipSigmas.md) · [自定义Sigmas](/nodes/02/ManualSigmas.md) · [设置第一个Sigma](/nodes/02/SetFirstSigma.md) · [分离Sigma](/nodes/02/SplitSigmas.md) · [分离Sigma降噪](/nodes/02/SplitSigmasDenoise.md) · [插值扩展Sigmas](/nodes/02/ExtendIntermediateSigmas.md)
