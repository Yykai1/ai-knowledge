#!/usr/bin/env python3
"""
导出Claude Code所有历史对话为Markdown文件
"""
import json
import os
import re
from datetime import datetime
from pathlib import Path

# Claude对话历史根目录
CLAUDE_DIR = Path.home() / ".claude"
PROJECTS_DIR = CLAUDE_DIR / "projects"
OUTPUT_DIR = Path.home() / "Desktop" / "Claude_Conversations"

def decode_unicode_escape(text):
    """解码Unicode转义字符"""
    if not text:
        return text
    # 处理 \\uXXXX 格式
    return text.encode('utf-8').decode('unicode-escape')

def extract_text_from_content(content):
    """从content中提取文本"""
    if isinstance(content, str):
        return content

    if isinstance(content, list):
        texts = []
        for item in content:
            if isinstance(item, dict):
                if 'text' in item:
                    texts.append(item['text'])
                elif 'content' in item:
                    texts.append(extract_text_from_content(item['content']))
            elif isinstance(item, str):
                texts.append(item)
        return '\n'.join(texts)

    if isinstance(content, dict):
        if 'text' in content:
            return content['text']
        elif 'content' in content:
            return extract_text_from_content(content['content'])

    return str(content) if content else ""

def format_timestamp(timestamp_str):
    """格式化时间戳"""
    try:
        dt = datetime.fromisoformat(timestamp_str.replace('Z', '+00:00'))
        return dt.strftime('%Y-%m-%d %H:%M:%S')
    except:
        return timestamp_str

def get_session_summary(jsonl_file):
    """获取会话摘要信息"""
    summaries = []
    try:
        with open(jsonl_file, 'r', encoding='utf-8') as f:
            for line in f:
                try:
                    data = json.loads(line.strip())
                    if data.get('type') == 'summary':
                        summaries.append(data.get('summary', 'Unknown'))
                except:
                    continue
    except Exception as e:
        print(f"读取文件出错 {jsonl_file}: {e}")

    return summaries[0] if summaries else jsonl_file.stem

def convert_session_to_markdown(jsonl_file):
    """将单个会话转换为Markdown格式"""
    messages = []

    try:
        with open(jsonl_file, 'r', encoding='utf-8') as f:
            for line_num, line in enumerate(f, 1):
                line = line.strip()
                if not line:
                    continue

                try:
                    data = json.loads(line)

                    # 跳过summary类型的记录
                    if data.get('type') == 'summary':
                        continue

                    msg_type = data.get('type', 'unknown')
                    timestamp = format_timestamp(data.get('timestamp', ''))

                    # 提取消息内容
                    message = data.get('message', {})
                    role = message.get('role', msg_type)
                    content = message.get('content', '')

                    # 转换content为文本
                    text = extract_text_from_content(content)

                    # 提取工具调用信息
                    tool_use = data.get('toolUse')
                    if tool_use:
                        tool_name = tool_use.get('name', '')
                        tool_input = tool_use.get('input', {})
                        text = f"\n🔧 **工具调用**: `{tool_name}`\n"
                        if tool_input:
                            text += f"\n**参数**:\n```json\n{json.dumps(tool_input, indent=2, ensure_ascii=False)}\n```\n"

                    # 提取工具结果
                    tool_result = data.get('toolUseResult')
                    if tool_result:
                        stdout = tool_result.get('stdout', '')
                        stderr = tool_result.get('stderr', '')
                        text = f"\n📤 **工具结果**\n"
                        if stdout:
                            text += f"\n**输出**:\n```\n{stdout[:500]}\n```\n"
                        if stderr:
                            text += f"\n**错误**:\n```\n{stderr[:500]}\n```\n"

                    if not text:
                        continue

                    # 格式化消息
                    formatted_msg = f"\n### {role.upper()} - {timestamp}\n\n{text}\n"
                    messages.append(formatted_msg)

                except json.JSONDecodeError as e:
                    print(f"JSON解析错误 (行 {line_num}): {e}")
                    continue
                except Exception as e:
                    print(f"处理消息出错 (行 {line_num}): {e}")
                    continue

    except Exception as e:
        print(f"读取文件出错 {jsonl_file}: {e}")
        return None

    if not messages:
        return None

    # 获取会话摘要
    summary = get_session_summary(jsonl_file)

    # 构建Markdown文档
    project_name = jsonl_file.parent.parent.name.replace('-', ' ')[1:]  # 移除开头的'-'

    markdown = f"# {summary}\n\n"
    markdown += f"**项目**: {project_name}\n"
    markdown += f"**会话ID**: {jsonl_file.stem}\n"
    markdown += f"**消息数量**: {len(messages)}\n"
    markdown += f"**导出时间**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n"
    markdown += "---\n"

    for msg in messages:
        markdown += msg

    return markdown

def export_all_conversations():
    """导出所有对话"""
    # 创建输出目录
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    # 查找所有JSONL文件
    jsonl_files = list(PROJECTS_DIR.rglob("*.jsonl"))

    if not jsonl_files:
        print("未找到任何对话历史文件")
        return

    print(f"找到 {len(jsonl_files)} 个对话文件\n")

    exported_count = 0
    failed_count = 0

    for jsonl_file in sorted(jsonl_files):
        print(f"正在导出: {jsonl_file.name}")

        # 转换为Markdown
        markdown = convert_session_to_markdown(jsonl_file)

        if markdown:
            # 生成文件名
            summary = get_session_summary(jsonl_file)
            safe_summary = re.sub(r'[^\w\s-]', '', summary)[:50]
            timestamp = datetime.fromtimestamp(jsonl_file.stat().st_mtime).strftime('%Y%m%d_%H%M%S')
            filename = f"{timestamp}_{safe_summary}_{jsonl_file.stem[:8]}.md"

            # 保存文件
            output_file = OUTPUT_DIR / filename
            try:
                output_file.write_text(markdown, encoding='utf-8')
                print(f"  ✅ 已导出: {filename}")
                exported_count += 1
            except Exception as e:
                print(f"  ❌ 保存失败: {e}")
                failed_count += 1
        else:
            print(f"  ⚠️  跳过（无有效消息）")
            failed_count += 1

    print(f"\n{'='*60}")
    print(f"导出完成！")
    print(f"成功: {exported_count} 个")
    print(f"失败: {failed_count} 个")
    print(f"输出目录: {OUTPUT_DIR}")
    print(f"{'='*60}")

if __name__ == "__main__":
    export_all_conversations()
