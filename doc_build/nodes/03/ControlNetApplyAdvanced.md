> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 应用ControlNet（旧版高级）（ControlNetApplyAdvanced）

<div class="node-meta"><code>ControlNetApplyAdvanced</code><span>model/conditioning/controlnet</span><span>角色：条件修饰</span><span class="star">★ 常用节点</span></div>

此节点根据图像和控制网模型，对 conditioning 数据应用高级控制网变换。它允许对控制网对生成内容的影响进行精细调整，从而实现对 conditioning 的更精确和多样化的修改。

## 参数

| 参数              | 类型                       | 默认 / 范围             | 说明                          |
| --------------- | ------------------------ | ------------------- | --------------------------- |
| `positive`      | CONDITIONING · 条件        | —（连线输入）             | 你希望出现的内容，来自 CLIPTextEncode。 |
| `negative`      | CONDITIONING · 条件        | —（连线输入）             | 你不希望出现的内容，CFG>1 时才生效。       |
| `control_net`   | CONTROL_NET · ControlNet | —（连线输入）             | 由 ControlNetLoader 加载后的对象。  |
| `image`         | IMAGE · 图像               | —（连线输入）             | RGB 图像输入；尺寸不一致会被缩放或裁切。      |
| `strength`      | FLOAT                    | 0.0 \~ 10.0，步长 0.01 | 该节点作用的整体强度，1.0 为默认，0 相当于旁路。 |
| `start_percent` | FLOAT                    | 0.0 \~ 1.0，步长 0.001 | 从采样进度的该比例开始生效，0 为起点。        |
| `end_percent`   | FLOAT                    | 0.0 \~ 1.0，步长 0.001 | 到该比例停止生效，1 为终点。             |
| `vae`（选填）       | VAE · 自编码器               | —（连线输入）             | 潜空间与像素空间的编解码器，必须与主模型同家族。    |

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

把控制图施加到条件上，是 ControlNet 的实际使用节点。

输入：`positive` / `negative`（来自提示词编码）、`control_net`（模型）、`image`（参考图）。输出**改写后的** positive 和 negative，要接给 `KSampler`，不要再接原提示词。

`strength` 0.6~~0.9 常用，1.0 会完全锁死构图；`start_percent` / `end_percent` 控制在采样过程的哪一段生效，0.0~~1.0 是全段。

## 端口与连线示意

![ControlNetApplyAdvanced 端口与连线示意](/svg/ControlNetApplyAdvanced.svg)

## 实战提示

- ControlNet 强度过高会「糊住」画面失去生成感，一般从 0.6-0.8 起调。

## 同类节点

[应用ControlNet（旧版）](/nodes/03/ControlNetApply.md) · [设置UnionControlNet类型](/nodes/03/SetUnionControlNetType.md) · [应用ControlNet](/nodes/03/ControlNetApplySD3.md) · [应用ControlNet（阿里妈妈局部重绘）](/nodes/03/ControlNetInpaintingAliMamaApply.md)
