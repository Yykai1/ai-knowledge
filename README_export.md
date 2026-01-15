# Claude Code 对话历史导出说明

## 📁 导出位置

所有对话历史已导出到：`~/Desktop/Claude_Conversations/`

## 📊 导出统计

- **总对话数**: 23 个
- **总消息数**: 393 条
- **总行数**: 4,622 行
- **总大小**: 116.8 KB
- **导出时间**: 2026-01-14 12:29

## 📝 文件说明

### INDEX.md
索引文件，包含所有对话的列表和统计信息，按时间排序。

### 对话文件命名格式
```
[时间戳]_[标题]_[会话ID前8位].md
```

示例：
- `20260114_122820_MCP System Info Tool Development_e01cc442.md`

## 🔍 查找对话

1. **查看索引**: 打开 `INDEX.md` 浏览所有对话
2. **搜索文件**: 在文件管理器中搜索关键词
3. **按项目分组**: 索引文件中包含按项目分组的对话列表

## 📚 主要对话主题

1. **MCP System Info Tool Development** (102条消息)
   - 使用Spring AI实现MCP服务器
   - 获取电脑配置信息
   - 项目结构搭建和依赖配置

2. **Technical Documentation: Flux & Vector Database** (34条消息)
   - 技术文档编写
   - Flux和向量数据库相关

3. **Readme Request Failed** (57条消息)
   - 连接错误处理
   - 调试和问题排查

4. **f48f2529-2d1a-41ef-8105-db42eb75ee08** (16条消息)
   - MCP相关开发

## 🛠️ 重新导出

如需重新导出，运行以下命令：

```bash
cd /Users/yangyinkai/coding/java/ai-knowledge
python3 export_conversations.py
```

## 📖 文件格式

每个对话文件包含：
- 对话标题和摘要
- 项目名称
- 会话ID
- 消息总数
- 导出时间
- 完整对话内容（用户、助手、工具调用等）

## 📌 注意事项

- 所有文件使用UTF-8编码
- Markdown格式，可用任何Markdown查看器打开
- 工具调用和结果已包含在对话中
- 时间戳统一转换为本地时间格式

---

**生成工具**: export_conversations.py
**导出日期**: 2026-01-14
