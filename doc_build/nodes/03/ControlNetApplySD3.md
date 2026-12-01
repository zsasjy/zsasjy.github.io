> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 应用ControlNet（ControlNetApplySD3）

<div class="node-meta"><code>ControlNetApplySD3</code><span>model/conditioning/controlnet</span><span>角色：条件修饰</span></div>

此节点将 ControlNet 引导应用于 Stable Diffusion 3 条件输入。它接收正向和负向条件输入，以及一个 ControlNet 模型和一张图像，然后通过可调的强度和时序参数应用控制引导，从而影响生成过程。 **注意：** 此节点已被标记为弃用，并可能在未来的版本中移除。

## 参数

| 参数              | 类型                       | 默认 / 范围             | 说明                          |
| --------------- | ------------------------ | ------------------- | --------------------------- |
| `positive`      | CONDITIONING · 条件        | —（连线输入）             | 你希望出现的内容，来自 CLIPTextEncode。 |
| `negative`      | CONDITIONING · 条件        | —（连线输入）             | 你不希望出现的内容，CFG>1 时才生效。       |
| `control_net`   | CONTROL_NET · ControlNet | —（连线输入）             | 由 ControlNetLoader 加载后的对象。  |
| `vae`           | VAE · 自编码器               | —（连线输入）             | 过程中使用的 VAE 模型               |
| `image`         | IMAGE · 图像               | —（连线输入）             | RGB 图像输入；尺寸不一致会被缩放或裁切。      |
| `strength`      | FLOAT                    | 0.0 \~ 10.0，步长 0.01 | 该节点作用的整体强度，1.0 为默认，0 相当于旁路。 |
| `start_percent` | FLOAT                    | 0.0 \~ 1.0，步长 0.001 | 从采样进度的该比例开始生效，0 为起点。        |
| `end_percent`   | FLOAT                    | 0.0 \~ 1.0，步长 0.001 | 到该比例停止生效，1 为终点。             |

## 输出

| 输出       | 类型           | 说明 |
| -------- | ------------ | -- |
| positive | CONDITIONING | 条件 |
| negative | CONDITIONING | 条件 |

## 怎么接

- **上游**：CLIPTextEncode / 条件节点
- **下游**：KSampler.positive / negative
- **接线**：上游接 CLIPTextEncode 出来的条件，输出继续接 KSampler 的 `positive`/`negative`；多个条件修饰可以串联，后面的会覆盖或叠加前面的区域/强度设置。

## 使用案例

属于「条件修饰」类节点，向下游提供条件，最终进采样器的 positive 或 negative。从 `positive`、`negative`、`control_net` 开始填就能跑起来。典型接法：`CLIPTextEncode` → 本节点 → `KSampler.positive`。注意：ControlNet 强度过高会「糊住」画面失去生成感，一般从 0.6-0.8 起调。

## 端口与连线示意

![ControlNetApplySD3 端口与连线示意](/svg/ControlNetApplySD3.svg)

## 实战提示

- ControlNet 强度过高会「糊住」画面失去生成感，一般从 0.6-0.8 起调。

## 同类节点

[应用ControlNet（旧版）](/nodes/03/ControlNetApply.md) · [应用ControlNet（旧版高级）](/nodes/03/ControlNetApplyAdvanced.md) · [设置UnionControlNet类型](/nodes/03/SetUnionControlNetType.md) · [应用ControlNet（阿里妈妈局部重绘）](/nodes/03/ControlNetInpaintingAliMamaApply.md)
