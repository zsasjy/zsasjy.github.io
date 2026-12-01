> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# Lotus条件（LotusConditioning）

<div class="node-meta"><code>LotusConditioning</code><span>model/conditioning/lotus</span><span>角色：条件编码</span></div>

`LotusConditioning` 节点为 Lotus 模型提供固定的、预计算的条件化嵌入。由于 Lotus 使用带有空条件化的冻结编码器，该节点直接内联生成的提示嵌入，而不是运行推理或加载大型张量文件，因此其输出永远不会改变。返回的条件化可以直接接入期望 Lotus 兼容条件化的生成流程。

## 参数

该节点没有可调参数。

## 输出

| 输出           | 类型           | 说明 |
| ------------ | ------------ | -- |
| conditioning | CONDITIONING | 条件 |

## 怎么接

- **上游**：CLIP / CLIP_VISION / 编码模型
- **下游**：KSampler.positive / negative
- **接线**：把 CLIP（或视觉/音频编码器）接到本节点，输出的 CONDITIONING 接 KSampler 的 `positive` 或 `negative`；条件在采样器之前还可以继续用条件修饰节点加工。

## 使用案例

属于「条件编码」类节点，向下游提供条件，最终进采样器的 positive 或 negative。它没有必填参数，接上端口即可生效。典型接法：`CLIP` → 本节点 → `KSampler.positive`。输出类型是 CONDITIONING，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![LotusConditioning 端口与连线示意](/svg/LotusConditioning.svg)
