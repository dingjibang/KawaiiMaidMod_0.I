import json

# ---------- 配置区（按需修改） ----------
# 需要追加单位的字段 -> 单位
UNIT_MAP = {
    'price': 'USD',
    'price_postapoc': 'USD',
    'volume': 'ml',
    'weight': 'g',
}

# 需要直接删除的字段（原样跳过）
REMOVE_FIELDS = {'environmental_protection'}

# 无条件重命名：旧名 -> 新名
RENAME_MAP = {
    'ident': 'id',
}

# 条件重命名：当字段名 == old_key 且值 == old_val 时，重命名为 new_key，值改为 new_value
# 格式：(原字段名, 原值, 新字段名, 新值)
CONDITIONAL_RENAME = [
    ('ammo', 'battery', 'tool_ammo', ['battery']),
]

# 需要从 flags 列表中移除的 flag
REMOVE_FLAGS = {
    'FANCY',
    'SUPER_FANCY'
}

# 需要从 weapon_category 数组中移除的类别
REMOVE_WEAPON_CATEGORY = {
    'BLADED_FARMING',
    # 可在此添加其他需要移除的武器类别
}

# type 转换配置
# key: 旧 type 字符串 -> (新的 type 值, 需要插入的额外字段列表)
# 额外字段列表元素: (key, 固定值) 或 (key, '!id!') 表示取当前物品的 id
TYPE_CONVERSIONS = {
    'ARMOR': (
        'ITEM',
        [('subtypes', ['ARMOR'])]
    ),
    'AMMO': (
        'ITEM',
        [('subtypes', ['AMMO'])]
    ),
    'TOOL_ARMOR': (
        'ITEM',
        [('subtypes', ['ARMOR'])]
    ),
    'GUN': (
        'ITEM',
        [('subtypes', ['GUN'])]
    ),
    'GENERIC': (
        'ITEM',
        []
    ),
    'TOOL': (
        'ITEM',
        [('subtypes', ['TOOL'])]
    ),
}
# ---------------------------------------


def transform_item(item):
    """转换单个物品，返回一个新字典（保持字段顺序）"""

    # 1. 预处理：展开 armor_data / relic_data、重命名、删除、记录 id 和子类型标志
    item_id = None
    temp = {}
    need_tool_subtype = False
    need_armor_subtype = False
    need_artifact_subtype = False

    # 展开特殊嵌套字段：armor_data 和 relic_data
    expanded = []
    for k, v in item.items():
        if k == 'armor_data' and isinstance(v, dict):
            need_armor_subtype = True
            expanded.extend(v.items())       # 展开内容，不保留 armor_data 本身
        elif k == 'relic_data' and isinstance(v, dict):
            need_tool_subtype = True
            need_artifact_subtype = True
            expanded.extend(v.items())       # 展开内容
        else:
            expanded.append((k, v))

    for k, v in expanded:
        # 删除指定字段
        if k in REMOVE_FIELDS:
            continue

        # 检查是否需要追加 TOOL 子类型（power_draw / ammo 等）
        if k == 'power_draw' or k == 'ammo':
            need_tool_subtype = True
        if k == 'tool_ammo' and v == 'battery':
            need_tool_subtype = True

        # 条件重命名（优先于无条件重命名）
        new_key = None
        new_val = v
        for old_key, old_val, new_name, new_value in CONDITIONAL_RENAME:
            if k == old_key and v == old_val:
                new_key = new_name
                new_val = new_value
                break

        # 无条件重命名
        if new_key is None:
            new_key = RENAME_MAP.get(k, k)

        temp[new_key] = new_val
        if new_key == 'id':
            item_id = new_val

    # 2. 顺序重建：遍历 temp，执行类型转换及其他修改
    result = {}
    skip_keys = set()

    for k, v in temp.items():
        if k in skip_keys:
            continue

        if k == 'type' and v in TYPE_CONVERSIONS:
            new_type, extra_fields = TYPE_CONVERSIONS[v]
            result['type'] = new_type
            for ef_key, ef_val in extra_fields:
                if ef_val == '!id!':
                    ef_val = item_id or ''
                result[ef_key] = ef_val
                skip_keys.add(ef_key)
        else:
            # 特殊处理 extend 字段：清理其内部 flags
            if k == 'extend' and isinstance(v, dict):
                ext = dict(v)
                if 'flags' in ext and isinstance(ext['flags'], list):
                    ext['flags'] = [flag for flag in ext['flags'] if flag not in REMOVE_FLAGS]
                result[k] = ext
                continue

            # 移除根级指定 flags
            if k == 'flags' and isinstance(v, list):
                v = [flag for flag in v if flag not in REMOVE_FLAGS]
            # 移除 weapon_category 中指定类别
            elif k == 'weapon_category' and isinstance(v, list):
                v = [cat for cat in v if cat not in REMOVE_WEAPON_CATEGORY]
            # 数字 → 带单位字符串
            value = v
            if k in UNIT_MAP and isinstance(v, (int, float)):
                value = f"{v} {UNIT_MAP[k]}"
            result[k] = value

    # 3. 后处理：根据标志向 subtypes 追加子类型（无则创建，有则去重）
    def ensure_subtypes():
        if 'subtypes' not in result:
            result['subtypes'] = []
        return result['subtypes']

    if need_armor_subtype:
        st = ensure_subtypes()
        if 'ARMOR' not in st:
            st.append('ARMOR')

    if need_tool_subtype:
        st = ensure_subtypes()
        if 'TOOL' not in st:
            st.append('TOOL')

    if need_artifact_subtype:
        st = ensure_subtypes()
        if 'ARTIFACT' not in st:
            st.append('ARTIFACT')

    return result


def main(input_file, output_file):
    with open(input_file, 'r', encoding='utf-8') as f:
        data = json.load(f)

    if isinstance(data, list):
        data = [transform_item(obj) for obj in data]
    else:
        data = transform_item(data)

    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
        f.write('\n')


if __name__ == '__main__':
    files = [
        "weapon.json",
        "items.json",
        "classes.json",
        "mutations.json",
        "ammo.json",
        "materials.json",
        "nested.json",
    ]

    for file in files:
        main(file, file)