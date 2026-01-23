---
name: style-consistency-cskill
description: 确保Web页面的样式统一，分析设计令牌并检查代码合规性。
---
# 样式一致性代理 - Claude Skill

该技能允许 Claude 自动分析项目的样式规范（CSS 变量、Design Tokens），并检查代码中是否存在不符合规范的硬编码样式。

## 🚀 激活 (3层系统)

此技能使用精确的 3 层激活系统。

### 第一层：关键词
- "check style consistency" (检查样式一致性)
- "unify styles" (统一样式)
- "generate modern html" (生成现代 HTML)
- "create beautiful card" (创建美观卡片)
- "design system compliance" (设计系统合规性)
- "identify hardcoded styles" (识别硬编码样式)
- "style usage report" (样式使用报告)

### 第二层：模式
- `(?i)(check|audit|verify)\s+(style|design|css)\s+consistency`
- `(?i)(find|locate)\s+hardcoded\s+(colors|fonts|sizes)`
- `(?i)(generate|create)\s+(modern|beautiful)\s+(html|css|component|design)`
- `(?i)match\s+(the\s+)?design\s+(system|tokens)`

### 第三层：描述
专注于 Web 项目的前端样式一致性。1) 检查：通过提取 CSS 变量或 Tailwind 配置中的设计令牌，扫描代码识别违规样式。2) 生成：基于现代设计模板（Hero, Card, Login）生成美观的 HTML/CSS 组件，自动适配项目的 CSS 变量。帮助团队维护统一且高品质的视觉语言。

## 📋 何时使用

### 使用场景
- **设计审查**: "Check if all pages use the new color palette" (检查所有页面是否都使用了新调色板)
- **代码清理**: "Identify hardcoded colors in the src folder" (识别 src 文件夹中的硬编码颜色)
- **新功能验收**: "Verify style compliance for the dashboard component" (验证仪表板组件的样式合规性)

### 何时不使用
- **CSS 语法检查**: 使用 linter。
- **布局错乱修复**: 手动调试或使用浏览器工具。

## 🛠️ 工作原理

1.  **提取**: 解析 `index.css`, `tailwind.config.js` 等文件，建立 "允许值列表" (Allowlist)。
2.  **扫描**: 遍历目标文件，正则匹配颜色代码 (`#fff`, `rgb(...)`) 和尺寸。
3.  **验证**: 将匹配到的值与允许值列表比对。
4.  **报告**: 标记违规项。

## 🔄 工作流

### 1. 提取与检查
**用户**: "检查 `src/components` 的样式一致性。"
**操作**:
1.  自动寻找根目录下的 CSS 变量定义文件。
2.  运行 `token_extractor.py` 获取令牌。
3.  运行 `style_checker.py` 扫描 components 目录。
4.  生成报告列出不合规的行。

### 2. 生成现代组件
**用户**: "生成一个现代化的登录卡片 HTML。"
**操作**:
1.  分析项目 CSS 变量（如果存在）。
2.  运行 `component_generator.py`，参数为 `login_form`。
3.  输出包含 HTML 和 CSS 的代码块，样式自动匹配项目。

## 💻 可用工具和脚本

### `scripts/comprehensive_report.py`
**函数**: `comprehensive_style_report(target_path)`
**描述**: 完整流程：提取令牌 -> 扫描文件 -> 生成报告。
**强制性**: 是。

### `scripts/component_generator.py`
**函数**: `generate_component(template_name, project_root)`
**描述**: 基于模板生成现代化组件 (card, hero, login_form)。

### `scripts/token_extractor.py`
**函数**: `extract_design_tokens(project_root)`
**描述**: 从项目中提取设计变量。

### `scripts/style_checker.py`
**函数**: `check_files_for_style_violations(target_path, tokens)`
**描述**: 扫描文件查找违规样式。

## ⚠️ 错误处理

- **NoTokensFound**: 如果找不到样式定义文件，提示用户手动指定或使用默认宽松模式。

## ✅ 验证

- **误报控制**: 忽略注释中的颜色代码。

## 📝 使用示例

```
User: 检查当前项目的样式一致性
Claude: 正在分析设计系统...
Claude: 提取到 32 个颜色变量。
Claude: 正在扫描 src 目录...
Claude: 发现 5 处不一致:
- button.css: 第 10 行使用了 #ff0000，建议使用 var(--color-danger)
- header.js: 第 25 行使用了硬编码的 margin: 20px
```
