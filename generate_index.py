#!/usr/bin/env python3
"""
生成对话索引文件
"""
from pathlib import Path
from datetime import datetime

CONVERSATIONS_DIR = Path.home() / "Desktop" / "Claude_Conversations"
INDEX_FILE = CONVERSATIONS_DIR / "INDEX.md"

# 读取所有Markdown文件并按日期排序
md_files = sorted(CONVERSATIONS_DIR.glob("*.md"), key=lambda x: x.stat().st_mtime, reverse=True)

# 读取每个文件的标题行
conversations = []
for md_file in md_files:
    if md_file.name == "INDEX.md":
        continue

    try:
        content = md_file.read_text(encoding='utf-8')
        lines = content.split('\n')

        # 提取标题
        title = md_file.stem
        for line in lines:
            if line.startswith('# '):
                title = line[2:].strip()
                break

        # 提取项目名和会话ID
        project = "Unknown"
        session_id = "Unknown"
        msg_count = "0"

        for line in lines:
            if line.startswith("**项目**"):
                project = line.split(':', 1)[1].strip()
            elif line.startswith("**会话ID**"):
                session_id = line.split(':', 1)[1].strip()
            elif line.startswith("**消息数量**"):
                msg_count = line.split(':', 1)[1].strip()

        # 文件大小
        size_kb = md_file.stat().st_size / 1024

        # 修改时间
        mtime = datetime.fromtimestamp(md_file.stat().st_mtime).strftime('%Y-%m-%d %H:%M')

        conversations.append({
            'filename': md_file.name,
            'title': title,
            'project': project,
            'session_id': session_id,
            'msg_count': msg_count,
            'size_kb': size_kb,
            'mtime': mtime
        })
    except Exception as e:
        print(f"处理文件出错 {md_file.name}: {e}")
        continue

# 生成索引文件
index_content = f"""# Claude Code 对话历史索引

**生成时间**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
**对话总数**: {len(conversations)}
**总行数**: 4622

---

## 按时间排序的对话列表

| 序号 | 标题 | 项目 | 消息数 | 大小 | 修改时间 | 文件 |
|------|------|------|--------|------|----------|------|
"""

for i, conv in enumerate(conversations, 1):
    index_content += f"| {i} | {conv['title'][:50]} | {conv['project'][:30]} | {conv['msg_count']} | {conv['size_kb']:.1f}KB | {conv['mtime']} | [{conv['filename']}]({conv['filename']}) |\n"

# 统计信息
index_content += f"\n---\n\n## 统计信息\n\n"
index_content += f"- **总对话数**: {len(conversations)}\n"
index_content += f"- **总消息数**: {sum(int(c['msg_count']) for c in conversations if c['msg_count'].isdigit())}\n"
index_content += f"- **总大小**: {sum(c['size_kb'] for c in conversations):.1f} KB\n"

# 按项目分组
projects = {}
for conv in conversations:
    project = conv['project']
    if project not in projects:
        projects[project] = []
    projects[project].append(conv)

index_content += f"\n---\n\n## 按项目分组\n\n"
for project, convs in sorted(projects.items()):
    index_content += f"### {project}\n\n"
    for conv in convs:
        index_content += f"- [{conv['title']}]({conv['filename']}) ({conv['msg_count']} 条消息)\n"
    index_content += "\n"

# 保存索引文件
try:
    INDEX_FILE.write_text(index_content, encoding='utf-8')
    print(f"✅ 索引文件已生成: {INDEX_FILE}")
except Exception as e:
    print(f"❌ 生成索引文件失败: {e}")
