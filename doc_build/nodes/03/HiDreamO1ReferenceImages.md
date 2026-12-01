> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# HiDream-O1 参考图像（HiDreamO1ReferenceImages）

<div class="node-meta"><code>HiDreamO1ReferenceImages</code><span>model/conditioning/hidream</span><span>角色：条件修饰</span></div>

此节点将参考图像附加到正向和负向条件上，使下游节点可以使用这些参考图像来引导生成。参考图像按照输入端口的编号顺序使用。如果未连接任何参考图像，正向和负向条件将原样通过。

## 参数

| 参数           | 类型                | 默认 / 范围 | 说明                          |
| ------------ | ----------------- | ------- | --------------------------- |
| `positive`   | CONDITIONING · 条件 | —（连线输入） | 你希望出现的内容，来自 CLIPTextEncode。 |
| `negative`   | CONDITIONING · 条件 | —（连线输入） | 你不希望出现的内容，CFG>1 时才生效。       |
| `images`（选填） | COMFY_AUTOGROW_V3 | —（连线输入） | IMAGE 张量批次，可一次处理多张。         |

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

属于「条件修饰」类节点，向下游提供条件，最终进采样器的 positive 或 negative。从 `positive`、`negative` 开始填就能跑起来。典型接法：`CLIPTextEncode` → 本节点 → `KSampler.positive`。输出类型是 CONDITIONING，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![HiDreamO1ReferenceImages 端口与连线示意](/svg/HiDreamO1ReferenceImages.svg)

## 同类节点

[CLIP文本编码（HiDream）](/nodes/03/CLIPTextEncodeHiDream.md)
