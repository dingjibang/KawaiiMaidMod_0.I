import json
import os.path
from collections import OrderedDict

# ========== 配置区 ==========
# 需要提取 / 回写的源 JSON 文件列表
root = "../en-US/KawaiiMaidMod/"
INPUT_FILES = [
    "weapon.json",
    "items.json",
    "classes.json",
    "mutations.json",
    "ammo.json",
    "materials.json",
    "nested.json",
]

# 提取后生成的中间文件（待人工翻译）
EXTRACT_FILE = "translate.json.prepare"

# 人工翻译完成后用于回写的文件
TRANSLATION_FILE = "translate.json.prepare"
# ==============================

def load_json(path):
    with open(path, 'r', encoding='utf-8') as f:
        return json.load(f)

def save_json(data, path):
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
        f.write('\n')

def extract_translatable():
    """从所有源 JSON 提取待翻译字符串，保存到 EXTRACT_FILE"""
    all_entries = OrderedDict()

    for filepath in INPUT_FILES:
        filepath = os.path.join(root, filepath)
        try:
            data = load_json(filepath)
        except FileNotFoundError:
            print(f"警告：文件不存在，跳过 - {filepath}")
            continue
        if not isinstance(data, list):
            print(f"警告：{filepath} 不是数组，跳过")
            continue

        for item in data:
            if not isinstance(item, dict):
                continue
            item_id = item.get('id')
            if not item_id:
                continue

            # 处理 name 字段
            name = item.get('name')
            if name is not None:
                if isinstance(name, dict):
                    for sub_key in ('str', 'str_pl'):
                        if sub_key in name:
                            full_key = f"{item_id}_name_{sub_key}"
                            all_entries[full_key] = name[sub_key]
                elif isinstance(name, str):
                    full_key = f"{item_id}_name"
                    all_entries[full_key] = name

            # 处理 description 字段
            desc = item.get('description')
            if isinstance(desc, str):
                full_key = f"{item_id}_description"
                all_entries[full_key] = desc

    save_json(all_entries, os.path.join(root, EXTRACT_FILE))
    print(f"提取完成，共 {len(all_entries)} 个条目 → {EXTRACT_FILE}")

def apply_translations():
    """从翻译文件回写所有源 JSON（直接覆盖原文件）"""
    try:
        global TRANSLATION_FILE
        TRANSLATION_FILE = os.path.join(root, TRANSLATION_FILE)
        trans = load_json(TRANSLATION_FILE)
    except FileNotFoundError:
        print(f"找不到翻译文件 {TRANSLATION_FILE}，请先翻译并确保文件存在")
        return

    if not isinstance(trans, dict):
        print("翻译文件格式错误，必须是 JSON 对象")
        return

    for filepath in INPUT_FILES:
        filepath = os.path.join(root, filepath)

        try:
            data = load_json(filepath)
        except FileNotFoundError:
            print(f"警告：文件不存在，跳过 - {filepath}")
            continue
        if not isinstance(data, list):
            print(f"警告：{filepath} 不是数组，跳过")
            continue

        modified = False
        for item in data:
            item_id = item.get('id')
            if not item_id:
                continue

            # name 回写
            name = item.get('name')
            if isinstance(name, dict):
                for sub_key in ('str', 'str_pl'):
                    if sub_key in name:
                        full_key = f"{item_id}_name_{sub_key}"
                        if full_key in trans:
                            name[sub_key] = trans[full_key]
                            modified = True
            elif isinstance(name, str):
                full_key = f"{item_id}_name"
                if full_key in trans:
                    item['name'] = trans[full_key]
                    modified = True

            # description 回写
            desc = item.get('description')
            if isinstance(desc, str):
                full_key = f"{item_id}_description"
                if full_key in trans:
                    item['description'] = trans[full_key]
                    modified = True

        if modified:
            save_json(data, filepath)
            print(f"已更新 {filepath}")

    print("回写完成。")

if __name__ == '__main__':
    # 根据需要切换功能
    # extract_translatable()
    apply_translations()