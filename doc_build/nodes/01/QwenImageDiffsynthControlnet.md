> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# QwenImageDiffsynthControlnet（QwenImageDiffsynthControlnet）

<div class="node-meta"><code>QwenImageDiffsynthControlnet</code><span>model/patch/qwen</span><span>角色：模型补丁</span></div>

QwenImageDiffsynthControlnet 会将扩散合成控制网络补丁应用到基础模型上。它使用输入图像和可选遮罩，以可调节的强度引导模型的生成过程，输出一个已应用该控制网络影响的修补后模型，从而实现更可控的图像合成。

## 参数

| 参数                  | 类型           | 默认 / 范围               | 说明                                                       |
| ------------------- | ------------ | --------------------- | -------------------------------------------------------- |
| `model`             | MODEL · 扩散模型 | —（连线输入）               | 已应用扩散合成控制网络补丁的修改后模型                                      |
| `model_patch`       | MODEL_PATCH  | —（连线输入）               | 扩散模型（UNet/DiT）。通常来自 CheckpointLoaderSimple 或 UNETLoader。 |
| `vae`               | VAE · 自编码器   | —（连线输入）               | 扩散过程中使用的 VAE（变分自编码器）                                     |
| `image`             | IMAGE · 图像   | —（连线输入）               | RGB 图像输入；尺寸不一致会被缩放或裁切。                                   |
| `strength`          | FLOAT        | -10.0 \~ 10.0，步长 0.01 | 该节点作用的整体强度，1.0 为默认，0 相当于旁路。                              |
| `mask`（选填）          | MASK · 遮罩    | —（连线输入）               | 白色区域参与运算。                                                |
| `start_percent`（选填） | FLOAT        | 0.0 \~ 1.0，步长 0.001   | 去噪过程中控制网络开始生效的位置，以总采样步数的比例表示（默认值：0.0）                    |
| `end_percent`（选填）   | FLOAT        | 0.0 \~ 1.0，步长 0.001   | 去噪过程中控制网络停止生效的位置（默认值：1.0）                                |

## 输出

| 输出   | 类型    | 说明   |
| ---- | ----- | ---- |
| 扩散模型 | MODEL | 扩散模型 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：KSampler / 下一个补丁节点
- **接线**：串在模型链中间：上游接 CheckpointLoaderSimple / UNETLoader 的 MODEL，输出接 KSampler 的 `model` 或下一个补丁；多个补丁叠加时顺序会改变结果。

## 使用案例

属于「模型补丁」类节点，向下游提供可采样的模型对象。从 `model`、`model_patch`、`vae` 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler`。注意：遮罩白色为生效区、黑色为忽略区；边缘务必羽化 8-32px 避免硬边。

## 端口与连线示意

![QwenImageDiffsynthControlnet 端口与连线示意](/svg/QwenImageDiffsynthControlnet.svg)

## 实战提示

- 遮罩白色为生效区、黑色为忽略区；边缘务必羽化 8-32px 避免硬边。
- 补丁节点按「加载器 → 补丁 → 采样器」的顺序串接，顺序不同效果不同。
