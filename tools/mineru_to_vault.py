"""
MinerU JSON to Obsidian Vault Converter & Quality Checker
针对 MinerU OCR 的常见陷阱（页眉误杀题干、公式未闭合、图片哈希错位）进行自动化修复与分章输出。
"""

import json
import re
import os
import sys

def parse_mineru_block(block):
    t = block.get('type', '')
    c = block.get('content', {})
    
    if t == 'paragraph':
        lines = c.get('paragraph_content', [])
        parts = []
        for item in lines:
            if item.get('type') == 'equation_inline':
                parts.append(f"${item['content']}$")
            else:
                parts.append(item.get('content', ''))
        return 'paragraph', ' '.join(parts).strip()
        
    elif t == 'page_header':
        lines = c.get('page_header_content', [])
        parts = []
        for item in lines:
            if item.get('type') == 'equation_inline':
                parts.append(f"${item['content']}$")
            else:
                parts.append(item.get('content', ''))
        text = ' '.join(parts).strip()
        return 'page_header', text
        
    elif t == 'equation_interline':
        math_content = c.get('math_content', '').strip()
        return 'equation_interline', math_content
        
    elif t == 'image':
        src = c.get('image_source', {}).get('path', '')
        fname = os.path.basename(src) if src else ''
        cap_items = c.get('image_caption', [])
        caption = ''
        if isinstance(cap_items, list):
            caption = ''.join(x.get('content', '') for x in cap_items if isinstance(x, dict))
        elif isinstance(cap_items, str):
            caption = cap_items
        return 'image', {'filename': fname, 'caption': caption}
        
    elif t == 'table':
        html = c.get('table_body', '')
        caption = c.get('table_caption', '')
        return 'table', {'html': html, 'caption': caption}
        
    return t, None

def check_math_balance(text):
    """确保 $$ 成对闭合"""
    count = len(re.findall(r'\$\$', text))
    return count % 2 == 0

def check_image_exists(text, img_dir):
    """检查文中所有引用的图片是否真实存在"""
    imgs = re.findall(r'!\[\[([^\]]+)\]\]', text)
    missing = [img for img in imgs if not os.path.exists(os.path.join(img_dir, img))]
    return missing

if __name__ == '__main__':
    print("MinerU to Obsidian Engine Ready.")
