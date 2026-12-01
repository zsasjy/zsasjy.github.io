> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 应用 Anima LLLite（AnimaLLLiteApply）

<div class="node-meta"><code>AnimaLLLiteApply</code><span>model/patch/anima</span><span>角色：模型补丁</span></div>

AnimaLLLiteApply 将轻量级动画补丁应用于扩散模型，从而启用具有可调节强度和时间控制的可控图像到图像生成。它将预配置的模型补丁与输入图像及可选遮罩集成在一起，修改模型的注意力层和 MLP 层，以影响生成过程。

## 参数

| 参数              | 类型           | 默认 / 范围               | 说明                                                       |
| --------------- | ------------ | --------------------- | -------------------------------------------------------- |
| `model`         | MODEL · 扩散模型 | —（连线输入）               | 应用了动画补丁的扩散模型                                             |
| `model_patch`   | MODEL_PATCH  | —（连线输入）               | 扩散模型（UNet/DiT）。通常来自 CheckpointLoaderSimple 或 UNETLoader。 |
| `image`         | IMAGE · 图像   | —（连线输入）               | RGB 图像输入；尺寸不一致会被缩放或裁切。                                   |
| `strength`      | FLOAT        | -10.0 \~ 10.0，步长 0.01 | 该节点作用的整体强度，1.0 为默认，0 相当于旁路。                              |
| `start_percent` | FLOAT        | 0.0 \~ 1.0，步长 0.001   | 从采样进度的该比例开始生效，0 为起点。                                     |
| `end_percent`   | FLOAT        | 0.0 \~ 1.0，步长 0.001   | 到该比例停止生效，1 为终点。                                          |
| `mask`（选填）      | MASK · 遮罩    | —（连线输入）               | 白色区域参与运算。                                                |

## 输出

| 输出   | 类型    | 说明   |
| ---- | ----- | ---- |
| 扩散模型 | MODEL | 扩散模型 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：KSampler / 下一个补丁节点
- **接线**：串在模型链中间：上游接 CheckpointLoaderSimple / UNETLoader 的 MODEL，输出接 KSampler 的 `model` 或下一个补丁；多个补丁叠加时顺序会改变结果。

## 使用案例

属于「模型补丁」类节点，向下游提供可采样的模型对象。从 `model`、`model_patch`、`image` 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler`。注意：遮罩白色为生效区、黑色为忽略区；边缘务必羽化 8-32px 避免硬边。

## 端口与连线示意

![AnimaLLLiteApply 端口与连线示意](/svg/AnimaLLLiteApply.svg)

## 实战提示

- 遮罩白色为生效区、黑色为忽略区；边缘务必羽化 8-32px 避免硬边。
- 补丁节点按「加载器 → 补丁 → 采样器」的顺序串接，顺序不同效果不同。
