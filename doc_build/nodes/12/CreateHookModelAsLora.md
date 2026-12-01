> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 创建约束模型为LoRA（CreateHookModelAsLora）

<div class="node-meta"><code>CreateHookModelAsLora</code><span>advanced/hooks/create</span><span>角色：钩子</span></div>

此节点通过加载检查点权重并对模型和 CLIP 组件应用强度调整，以 LoRA（低秩适应）方式创建钩子模型。它允许您通过基于钩子的方法对现有模型应用 LoRA 风格的修改，从而实现微调和适应，而无需永久更改模型。该节点可以结合之前的钩子，并缓存已加载的权重以提高效率。

## 参数

| 参数               | 类型         | 默认 / 范围               | 说明                                          |
| ---------------- | ---------- | --------------------- | ------------------------------------------- |
| `ckpt_name`      | COMBO      | 文件/选项（运行时列出）          | 整合包（UNet+CLIP+VAE）文件名，放 models/checkpoints。 |
| `strength_model` | FLOAT      | -20.0 \~ 20.0，步长 0.01 | 作用在扩散模型上的权重。                                |
| `strength_clip`  | FLOAT      | -20.0 \~ 20.0，步长 0.01 | 作用在文本编码器上的权重。                               |
| `prev_hooks`（选填） | HOOKS · 钩子 | —（连线输入）               | —                                           |

## 输出

| 输出 | 类型    | 说明 |
| -- | ----- | -- |
| 钩子 | HOOKS | 钩子 |

## 怎么接

- **上游**：MODEL / CLIP / LORA
- **下游**：SetClipHooks / CombineHooks2 / 模型钩入口
- **接线**：输出 HOOKS 挂到模型的钩子入口（如 SetClipHooks、模型输入的 hooks 口），可再用 CombineHooks 合并多组。

## 使用案例

从 `ckpt_name`（文件/选项（运行时列出））、`strength_model`（1.0）、`strength_clip`（1.0） 开始填就能跑起来。典型接法：`MODEL` → 本节点 → `SetClipHooks`。输出类型是 HOOKS，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![CreateHookModelAsLora 端口与连线示意](/svg/CreateHookModelAsLora.svg)

## 同类节点

[创建约束LoRA](/nodes/12/CreateHookLora.md) · [创建约束LoRA（仅模型）](/nodes/12/CreateHookLoraModelOnly.md) · [创建约束模型为LoRA（仅模型）](/nodes/12/CreateHookModelAsLoraModelOnly.md)
