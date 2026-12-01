---
title: "文本前添加（AddTextPrefix）"
description: "对字符串做拼接、替换、截取、正则、大小写等处理，串联起提示词的自动化生成。"
sidebar: false
---

<div class="node-meta"><code>AddTextPrefix</code><span>text</span><span>角色：文本工具</span></div>

添加文本前缀节点通过将指定字符串添加到每个输入文本的开头来修改文本。该节点接收文本和前缀作为输入，然后返回合并后的结果。

## 参数

| 参数 | 类型 | 默认 / 范围 | 说明 |
| --- | --- | --- | --- |
| `texts` | STRING | 文本 | — |
| `prefix` | STRING | 文本 | 拼接在前面的字符串。 |

## 输出

| 输出 | 类型 | 说明 |
| --- | --- | --- |
| texts | STRING | 文本 |

## 怎么接

- **上游**：PrimitiveString / 上一级文本节点
- **下游**：CLIPTextEncode.text / SaveText / 其他文本节点
- **接线**：纯文本处理：上游接 PrimitiveString 或上一级文本节点，输出接 CLIPTextEncode 的 `text`、SaveText 或文件名参数，用来批量生成/改写提示词。

## 使用案例

从 `texts`（文本）、`prefix`（文本） 开始填就能跑起来。典型接法：`PrimitiveString` → 本节点 → `CLIPTextEncode.text`。输出类型是 STRING，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![AddTextPrefix 端口与连线示意](/svg/AddTextPrefix.svg)

## 同类节点

[保存文本](/nodes/09/SaveText) · [文本后添加](/nodes/09/AddTextSuffix) · [构建 JSON 提示（Ideogram）](/nodes/09/BuildJsonPromptIdeogram) · [大小写转换器](/nodes/09/CaseConverter) · [数组转字符串](/nodes/09/ConvertArrayToString) · [字典转字符串](/nodes/09/ConvertDictionaryToString) · [从JSON提取字符串](/nodes/09/JsonExtractString) · [融合文本序列](/nodes/09/MergeTextLists) · [正则表达式提取](/nodes/09/RegexExtract) · [正则表达式匹配](/nodes/09/RegexMatch) · [正则表达式替换](/nodes/09/RegexReplace) · [替换文本](/nodes/09/ReplaceText)

