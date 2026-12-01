> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 10 工具与流程控制

这一章是「胶水」：基础类型、数学运算、列表、逻辑判断、循环、种子控制。它们不产出画面，但决定了工作流是「一次性的」还是「可复用的」。

## 关联工作流

### 批量变体与流程控制

![批量变体与流程控制](/svg/wf-batch.svg)

<p class="figcap">把 batch_size 交给 EmptyLatentImage、种子设为 randomize，一次采样就能出 N 张不同构图；再配合 LatentBatchSeedBehavior 与 ImageFromBatch 可以逐张做后处理。</p>

## 本章节点分布

| 分类                    | 中文名         | 节点数 |
| --------------------- | ----------- | --- |
| `utilities`           | 实用工具        | 12  |
| `utilities/primitive` | 实用工具 · 基础类型 | 6   |
| `utilities/logic`     | 实用工具 · 逻辑   | 4   |
| `sd`                  | 流程控制        | 3   |
| `utilities/looping`   | 实用工具 · 循环   | 2   |

## 节点清单

### 实用工具

<span class="catpath">`utilities` · 12 个</span>

| 节点                                                                               | 角色   | 参数 | 输出                                                        |
| -------------------------------------------------------------------------------- | ---- | -- | --------------------------------------------------------- |
| [颜色转RGB整数](/nodes/10/ColorToRGBInt.md)<br/><code>ColorToRGBInt</code>            | 数值读取 | 1  | INT / COLOR / FLOAT                                       |
| [数学表达式](/nodes/10/ComfyMathExpression.md)<br/><code>ComfyMathExpression</code>   | 数值读取 | 2  | FLOAT / INT / BOOLEAN                                     |
| [数字转换](/nodes/10/ComfyNumberConvert.md)<br/><code>ComfyNumberConvert</code>      | 数值读取 | 1  | FLOAT / INT                                               |
| [创建边界框](/nodes/10/CreateBoundingBoxes.md)<br/><code>CreateBoundingBoxes</code>   | 输出落盘 | 6  | IMAGE / BOUNDING_BOX / ARRAY                              |
| [创建列表](/nodes/10/CreateList.md)<br/><code>CreateList</code>                      | 功能节点 | 1  | \*                                                        |
| [曲线编辑器](/nodes/10/CurveEditor.md)<br/><code>CurveEditor</code>                   | 功能节点 | 2  | CURVE                                                     |
| [自定义组合](/nodes/10/CustomCombo.md)<br/><code>CustomCombo</code>                   | 文本工具 | 1  | STRING / INT                                              |
| [GetItemFromList](/nodes/10/GetItemFromList.md)<br/><code>GetItemFromList</code> | 功能节点 | 2  | \*                                                        |
| [图像直方图](/nodes/10/ImageHistogram.md)<br/><code>ImageHistogram</code>             | 功能节点 | 1  | HISTOGRAM / HISTOGRAM / HISTOGRAM / HISTOGRAM / HISTOGRAM |
| [预览任意](/nodes/10/PreviewAny.md)<br/><code>PreviewAny</code>                      | 输出落盘 | 1  | STRING                                                    |
| [分辨率选择器](/nodes/10/ResolutionSelector.md)<br/><code>ResolutionSelector</code>    | 数值读取 | 4  | INT / INT                                                 |
| [种子](/nodes/10/SeedNode.md)<br/><code>SeedNode</code>                            | 数值读取 | 1  | INT                                                       |

### 实用工具 · 基础类型

<span class="catpath">`utilities/primitive` · 6 个</span>

| 节点                                                                                         | 角色   | 参数 | 输出           |
| ------------------------------------------------------------------------------------------ | ---- | -- | ------------ |
| [布尔值](/nodes/10/PrimitiveBoolean.md)<br/><code>PrimitiveBoolean</code>                     | 逻辑   | 1  | BOOLEAN      |
| [边界框](/nodes/10/PrimitiveBoundingBox.md)<br/><code>PrimitiveBoundingBox</code>             | 包围盒  | 4  | BOUNDING_BOX |
| [浮点数](/nodes/10/PrimitiveFloat.md)<br/><code>PrimitiveFloat</code>                         | 数值读取 | 1  | FLOAT        |
| [整数](/nodes/10/PrimitiveInt.md)<br/><code>PrimitiveInt</code>                              | 数值读取 | 1  | INT          |
| [字符串](/nodes/10/PrimitiveString.md)<br/><code>PrimitiveString</code>                       | 文本工具 | 1  | STRING       |
| [字符串（多行）](/nodes/10/PrimitiveStringMultiline.md)<br/><code>PrimitiveStringMultiline</code> | 文本工具 | 1  | STRING       |

### 实用工具 · 逻辑

<span class="catpath">`utilities/logic` · 4 个</span>

| 节点                                                                  | 角色   | 参数 | 输出                 |
| ------------------------------------------------------------------- | ---- | -- | ------------------ |
| [与](/nodes/10/ComfyAndNode.md)<br/><code>ComfyAndNode</code>        | 逻辑   | 1  | BOOLEAN            |
| [非](/nodes/10/ComfyNotNode.md)<br/><code>ComfyNotNode</code>        | 逻辑   | 1  | BOOLEAN            |
| [或](/nodes/10/ComfyOrNode.md)<br/><code>ComfyOrNode</code>          | 逻辑   | 1  | BOOLEAN            |
| [切换](/nodes/10/ComfySwitchNode.md)<br/><code>ComfySwitchNode</code> | 功能节点 | 3  | COMFY_MATCHTYPE_V3 |

### 流程控制

<span class="catpath">`sd` · 3 个</span>

| 节点                                                                         | 角色   | 参数 | 输出                                |
| -------------------------------------------------------------------------- | ---- | -- | --------------------------------- |
| [LoopIteration](/nodes/10/LoopIteration.md)<br/><code>LoopIteration</code> | 数值读取 | 6  | INT / BOOLEAN / BOOLEAN / \* / \* |
| [LoopProgress](/nodes/10/LoopProgress.md)<br/><code>LoopProgress</code>    | 输出落盘 | 3  | INT                               |
| [LoopResult](/nodes/10/LoopResult.md)<br/><code>LoopResult</code>          | 输出落盘 | 1  | —                                 |

### 实用工具 · 循环

<span class="catpath">`utilities/looping` · 2 个</span>

| 节点                                                             | 角色   | 参数 | 输出                                                                |
| -------------------------------------------------------------- | ---- | -- | ----------------------------------------------------------------- |
| [EndLoop](/nodes/10/EndLoop.md)<br/><code>EndLoop</code>       | 功能节点 | 4  | COMFY_MATCHTYPE_V3                                                |
| [StartLoop](/nodes/10/StartLoop.md)<br/><code>StartLoop</code> | 数值读取 | 4  | INT / BOOLEAN / BOOLEAN / COMFY_MATCHTYPE_V3 / COMFY_MATCHTYPE_V3 |
