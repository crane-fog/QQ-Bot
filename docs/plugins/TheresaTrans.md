# TheresaTrans

## 简介
在中文和英文之间翻译群聊消息的插件。

## 基本信息
- 插件名：`TheresaTrans`
- 类型：`Group`
- 作者：`Heai`
- 文档由AI生成：`是`

## 触发方式
- 触发命令：`Theresa translate <文本>`、`Theresa trans <文本>`

## 生效条件
- 需要在 `plugins.toml` 中启用
- 受 `groups.toml` 群启用控制
- 不要求数据库
- 无额外权限限制

## 配置项
- 无插件专属 `self.config` 配置项

## 执行逻辑
- 对同一用户做 1 秒冷却控制
- 去掉 CQ 码后提取待翻译内容
- 使用 `prompt.j2` 生成系统提示词
- 通过 `Theresa_simple` 配置调用远程 LLM，并以回复消息形式发送翻译结果

## 外部依赖
- AI 服务配置：`configs/ai.toml` 中的 `[profile.Theresa_simple]` 及其引用的 `[provider.*]` 服务商
- 本地模板：`plugins/TheresaTrans/prompt.j2`

## 注意事项
- 依赖外部 LLM 接口
- 中文消息翻译为英文，英文消息翻译为中文

## 相关代码
- `plugins/TheresaTrans/TheresaTrans.py`
- `plugins/TheresaTrans/prompt.j2`
- `src/agent/AIService.py`
