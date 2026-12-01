> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# LTXV 时空引导（STG）（LTXVSpatioTemporalGuidance）

<div class="node-meta"><code>LTXVSpatioTemporalGuidance</code><span>advanced/guidance</span><span>角色：模型补丁</span></div>

此节点通过在每个采样步骤额外运行一次前向传播，提升 LTXV 视频生成的空间细节与运动连贯性。在这额外的一次前向传播中，所选 transformer 块的自注意力被退化为值直通（value passthrough），并引导生成远离该退化结果。

## 参数

| 参数              | 类型           | 默认 / 范围              | 说明                                                    |
| --------------- | ------------ | -------------------- | ----------------------------------------------------- |
| `model`         | MODEL · 扩散模型 | —（连线输入）              | 附加了时空引导函数的克隆模型。                                       |
| `scale`         | FLOAT        | 0.0 \~ 100.0，步长 0.01 | 应用于去噪结果的引导强度。设为 0 时，引导不产生任何效果。（默认值：1.0）               |
| `blocks`        | STRING       | 文本                   | 以逗号分隔的要扰动的 transformer 块索引。仅使用数值，其他字符都会被忽略。（默认值："29"） |
| `start_percent` | FLOAT        | 0.0 \~ 1.0，步长 0.001  | 采样过程中引导开始的比例位置。这是一个高级参数。（默认值：0.0）                     |
| `end_percent`   | FLOAT        | 0.0 \~ 1.0，步长 0.001  | 采样过程中引导结束的比例位置。这是一个高级参数。（默认值：1.0）                     |

## 输出

| 输出    | 类型    | 说明   |
| ----- | ----- | ---- |
| MODEL | MODEL | 扩散模型 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：KSampler / 下一个补丁节点
- **接线**：串在模型链中间：上游接 CheckpointLoaderSimple / UNETLoader 的 MODEL，输出接 KSampler 的 `model` 或下一个补丁；多个补丁叠加时顺序会改变结果。

## 使用案例

属于「模型补丁」类节点，向下游提供可采样的模型对象。从 `model`、`scale`（1.0）、`blocks`（29） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler`。输出类型是 MODEL，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![LTXVSpatioTemporalGuidance 端口与连线示意](/svg/LTXVSpatioTemporalGuidance.svg)

## 同类节点

[CFG归一化](/nodes/12/CFGNorm.md) · [CFGZeroStar](/nodes/12/CFGZeroStar.md) · [LTXV 模态引导（音视频耦合）](/nodes/12/LTXVModalityGuidance.md) · [归一化注意力引导](/nodes/12/NAGuidance.md) · [跳过层引导（DiT）](/nodes/12/SkipLayerGuidanceDiT.md) · [跳过层引导（DiT简化）](/nodes/12/SkipLayerGuidanceDiTSimple.md) · [跳过层引导（SD3）](/nodes/12/SkipLayerGuidanceSD3.md) · [切向阻尼CFG](/nodes/12/TCFG.md)
