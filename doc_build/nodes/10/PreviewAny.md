> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 预览任意（PreviewAny）

<div class="node-meta"><code>PreviewAny</code><span>utilities</span><span>角色：输出落盘</span></div>

PreviewAny 可将任意输入值转换为可读文本，以便你进行检查。字符串会原样传递，数字和布尔值会变为纯文本，其他数据类型会尽可能序列化为 JSON（如果序列化失败，则回退为其普通字符串形式）。生成的文本会显示在用户界面中，同时也会作为 STRING 输出返回，以供进一步处理。

## 参数

| 参数       | 类型 | 默认 / 范围 | 说明       |
| -------- | -- | ------- | -------- |
| `source` | \* | —（连线输入） | 提供内容的一方。 |

## 输出

| 输出 | 类型     | 说明 |
| -- | ------ | -- |
| 文本 | STRING | 文本 |

## 怎么接

- **上游**：VAEDecode / CreateVideo / SaveAudio
- **下游**：—（终点）
- **接线**：把 `out0` 接进来即完成收尾：结果写入 `output/` 目录，并在节点上直接显示预览。需要保留元数据时，PNG 会把整份工作流写进文件，拖回 ComfyUI 即可复现。

## 使用案例

从 `source` 开始填就能跑起来。典型上游是 `VAEDecode`。输出类型是 STRING，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![PreviewAny 端口与连线示意](/svg/PreviewAny.svg)

## 同类节点

[颜色转RGB整数](/nodes/10/ColorToRGBInt.md) · [数学表达式](/nodes/10/ComfyMathExpression.md) · [数字转换](/nodes/10/ComfyNumberConvert.md) · [创建边界框](/nodes/10/CreateBoundingBoxes.md) · [创建列表](/nodes/10/CreateList.md) · [曲线编辑器](/nodes/10/CurveEditor.md) · [自定义组合](/nodes/10/CustomCombo.md) · [GetItemFromList](/nodes/10/GetItemFromList.md) · [图像直方图](/nodes/10/ImageHistogram.md) · [分辨率选择器](/nodes/10/ResolutionSelector.md) · [种子](/nodes/10/SeedNode.md)
