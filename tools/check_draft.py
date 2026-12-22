"""
考研知识库 - PDF转MD自动化质检工作流脚本
用于对刚从 MinerU / OCR 转换出来的 Markdown 逐文件进行质量体检
"""

import os
import re
import sys
from pathlib import Path

def inspect_markdown_file(file_path):
    issues = []
    warnings = []
    
    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()
        lines = content.splitlines()

    file_dir = os.path.dirname(file_path)
    
    # 1. 检查 $$ 成对闭合
    dd_matches = re.findall(r'\$\$', content)
    if len(dd_matches) % 2 != 0:
        issues.append(f"【严重错误】$$ 跨行公式块未闭合（数量为奇数: {len(dd_matches)}）！会导致 Obsidian 渲染崩坏。")

    # 2. 检查 LaTeX 环境未闭合
    env_types = ['array', 'matrix', 'pmatrix', 'bmatrix', 'cases', 'aligned']
    for env in env_types:
        begins = len(re.findall(r'\\begin\{' + env + r'\}', content))
        ends = len(re.findall(r'\\end\{' + env + r'\}', content))
        if begins != ends:
            issues.append(f"【公式环境未闭合】\\begin{{{env}}} ({begins}处) 与 \\end{{{env}}} ({ends}处) 数量不匹配！")

    # 3. 检查图片引用与文件存在性
    # 匹配 ![[xxx.jpg]] 或 ![](path/xxx.jpg)
    wiki_imgs = re.findall(r'!\[\[([^\]]+)\]\]', content)
    md_imgs = re.findall(r'!\[.*?\]\((.*?)\)', content)
    all_imgs = wiki_imgs + md_imgs
    
    missing_imgs = []
    for img_ref in all_imgs:
        # 去除尺寸参数如 ![[img.jpg|300]]
        clean_img = img_ref.split('|')[0].strip()
        if not clean_img.lower().endswith(('.jpg', '.jpeg', '.png', '.webp', '.bmp', '.svg')):
            continue
        
        # 探测可能存放的图片位置（跨平台兼容 Windows / Mac）
        vault_root = str(Path(__file__).resolve().parent.parent)
        possible_paths = [
            os.path.join(file_dir, clean_img),
            os.path.join(file_dir, 'images', clean_img),
            os.path.join(file_dir, 'assets', clean_img),
            os.path.join(vault_root, '通信原理', 'images', clean_img),
            os.path.join(vault_root, '_extracted', clean_img),
            os.path.join(vault_root, clean_img)
        ]
        
        exists = any(os.path.exists(p) for p in possible_paths)
        if not exists:
            missing_imgs.append(clean_img)
            
    if missing_imgs:
        issues.append(f"【图片断链】发现 {len(missing_imgs)} 张图片在本地未找到: {missing_imgs[:5]}...")

    # 4. 检查疑似被截断的题干（以“试”、“则”、“求：”结尾但下一行为空或分割线）
    for i, line in enumerate(lines):
        line_clean = line.strip()
        if re.search(r'(试$|试：$|则$|求：$|计算：$)', line_clean):
            # 检查下一非空行
            next_line = ""
            for j in range(i + 1, min(i + 4, len(lines))):
                if lines[j].strip():
                    next_line = lines[j].strip()
                    break
            if next_line.startswith('---') or next_line.startswith('###') or not next_line:
                warnings.append(f"第 {i+1} 行疑似题干截断/缺失子问: \"{line_clean}\"")

    # 5. 检查孤立残片（单行仅包含极短公式如 $t = \pm T_b$）
    for i, line in enumerate(lines):
        line_clean = line.strip()
        if re.match(r'^\$[a-zA-Z0-9_\^\+\-\=,\s\\]+\$$', line_clean) and len(line_clean) < 25:
            warnings.append(f"第 {i+1} 行疑似 MinerU 遗留的页眉孤立残片公式: \"{line_clean}\"")

    return {
        'path': file_path,
        'filename': os.path.basename(file_path),
        'issues': issues,
        'warnings': warnings,
        'img_count': len(all_imgs),
        'math_block_count': len(dd_matches) // 2
    }

def run_workflow_check(target_dir):
    p = Path(target_dir)
    md_files = list(p.rglob("*.md"))
    
    # 过滤掉 README.md 和模板
    md_files = [f for f in md_files if f.name.lower() != 'readme.md']
    
    print(f"\n=======================================================")
    print(f" 📂 待检目标目录: {target_dir}")
    print(f" 📑 发现待检 Markdown 草稿: {len(md_files)} 个")
    print(f"=======================================================\n")
    
    if not md_files:
        print("💡 当前待检区为空。请将刚转好的 Markdown 文件和对应图片放入本文件夹中，然后再运行检查！\n")
        return

    all_passed = True
    for f in md_files:
        result = inspect_markdown_file(str(f))
        status = "🟢 合格" if not result['issues'] else "🔴 存在严重错误"
        if result['issues']:
            all_passed = False
            
        print(f"📄 文件: {result['filename']}")
        print(f"   - 状态: {status}")
        print(f"   - 包含公式块: {result['math_block_count']} 处 | 引用图片: {result['img_count']} 张")
        
        if result['issues']:
            print("   ❌ 严重阻碍（必须修复）:")
            for issue in result['issues']:
                print(f"      • {issue}")
                
        if result['warnings']:
            print("   ⚠️ 疑似瑕疵（建议核对）:")
            for warn in result['warnings'][:5]:
                print(f"      • {warn}")
            if len(result['warnings']) > 5:
                print(f"      ... 还有 {len(result['warnings']) - 5} 处类似提示")
                
        print("-" * 55)

    print("\n" + "=" * 55)
    if all_passed:
        print("🎉 恭喜！当前待检区所有草稿全部通过核心质检，可正式移入各学科知识库！")
    else:
        print("⚠️ 存在格式或公式错误，请参考上方提示修复后，再正式移入知识库。")
    print("=" * 55 + "\n")

if __name__ == '__main__':
    default_target = str(Path(__file__).resolve().parent.parent / "00_PDF转MD待检区")
    target = sys.argv[1] if len(sys.argv) > 1 else default_target
    run_workflow_check(target)
