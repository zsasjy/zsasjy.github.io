> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 自适应投影引导（APG）

<div class="node-meta"><code>APG</code><span>model/sampling/custom</span><span>角色：模型补丁</span></div>

APG（自适应投影引导）节点通过调整扩散过程中引导的应用方式来修改采样过程。它将引导向量相对于条件输出分解为平行分量和正交分量，从而实现更可控的图像生成。该节点提供了用于缩放引导、归一化其幅度以及应用动量以在扩散步骤之间实现更平滑过渡的参数。

## 参数

| 参数               | 类型           | 默认 / 范围               | 说明                                       |
| ---------------- | ------------ | --------------------- | ---------------------------------------- |
| `model`          | MODEL · 扩散模型 | —（连线输入）               | 返回已在其采样过程中应用自适应投影引导的修改后模型                |
| `eta`            | FLOAT        | -10.0 \~ 10.0，步长 0.01 | 控制平行引导向量的缩放。设置为 1 时采用默认 CFG 行为（默认值：1.0）。 |
| `norm_threshold` | FLOAT        | 0.0 \~ 50.0，步长 0.1    | —                                        |
| `momentum`       | FLOAT        | -5.0 \~ 1.0，步长 0.01   | —                                        |

## 输出

| 输出    | 类型    | 说明   |
| ----- | ----- | ---- |
| MODEL | MODEL | 扩散模型 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：KSampler / 下一个补丁节点
- **接线**：串在模型链中间：上游接 CheckpointLoaderSimple / UNETLoader 的 MODEL，输出接 KSampler 的 `model` 或下一个补丁；多个补丁叠加时顺序会改变结果。

## 使用案例

属于「模型补丁」类节点，向下游提供可采样的模型对象。从 `model`、`eta`（1.0）、`norm_threshold`（5.0） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler`。输出类型是 MODEL，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![APG 端口与连线示意](/svg/APG.svg)

## 同类节点

[自定义采样器](/nodes/02/SamplerCustom.md) · [自定义采样器（高级）](/nodes/02/SamplerCustomAdvanced.md)
