> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 模型计算Dtype（ModelComputeDtype）

<div class="node-meta"><code>ModelComputeDtype</code><span>advanced/debug</span><span>角色：模型补丁</span></div>

ModelComputeDtype 节点会更改模型在处理过程中使用的计算数据类型（精度）。它会创建输入模型的副本，并应用所选的精度设置，具体取决于你的硬件，这有助于优化内存使用和性能。这对于调试和测试不同的精度配置非常有用。

## 参数

| 参数      | 类型           | 默认 / 范围                | 说明                                       |
| ------- | ------------ | ---------------------- | ---------------------------------------- |
| `model` | MODEL · 扩散模型 | —（连线输入）                | 应用了新计算数据类型的已修改模型                         |
| `dtype` | COMBO        | default、fp32、fp16、bf16 | 要应用于模型的计算数据类型（默认值："default"）。此参数标记为高级选项。 |

## 输出

| 输出   | 类型    | 说明   |
| ---- | ----- | ---- |
| 扩散模型 | MODEL | 扩散模型 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：KSampler / 下一个补丁节点
- **接线**：串在模型链中间：上游接 CheckpointLoaderSimple / UNETLoader 的 MODEL，输出接 KSampler 的 `model` 或下一个补丁；多个补丁叠加时顺序会改变结果。

## 使用案例

属于「模型补丁」类节点，向下游提供可采样的模型对象。从 `model`、`dtype`（default、fp32、fp16、bf16） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler`。输出类型是 MODEL，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![ModelComputeDtype 端口与连线示意](/svg/ModelComputeDtype.svg)

## 同类节点

[EasyCache](/nodes/12/EasyCache.md) · [惰性缓存](/nodes/12/LazyCache.md)
