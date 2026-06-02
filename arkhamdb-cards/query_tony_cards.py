#!/usr/bin/env python3
"""
查询Tony Morgan高优先级升级卡的完整卡面信息
"""

import json
import os
import sys
from pathlib import Path

BASE_DIR = Path(__file__).parent
INDEXES_DIR = BASE_DIR / "data" / "indexes"
CARDS_DIR = BASE_DIR / "data" / "cards"

# 需要查询的卡牌列表
cards_to_query = [
    # T0核心
    ("Switchblade", ["01544", "01044", "02152", "60307"]),
    ("Switchblade (2)", ["02152"]),  # XP 2版本
    ("Switchblade (4)", []),  # 可能需要特殊查找
    ("Leo De Luca", ["01048", "01054", "01548", "01554"]),
    ("Lucky Cigarette Case", ["04107", "60308", "12044", "60326"]),
    ("Lucky Cigarette Case (2)", ["60326"]),  # XP 3版本
    
    # T1强力
    ("Reliable", ["04020"]),
    ("Hard Knocks", ["01049", "01549", "07266", "50005"]),
    ("Hard Knocks (4)", ["07266"]),  # XP 4版本
    ("Steadfast", ["05022"]),
    ("Garrote Wire", ["06280"]),
    ("Garrote Wire (3)", []),  # XP 2的升级版
    
    # 签名卡
    ("Tony's .38 Long Colt", ["06011"]),
    ("Bounty Contracts", ["06010"]),
    
    # 其他
    ("Lone Wolf", ["02188"]),
    ("Crystallizer of Dreams", ["06024"]),
]

def find_card_file(card_code):
    """根据卡牌代码找到对应的文件"""
    # 检查所有JSON文件
    for json_file in CARDS_DIR.glob("*.json"):
        with open(json_file, 'r', encoding='utf-8') as f:
            try:
                cards = json.load(f)
                if isinstance(cards, list):
                    for card in cards:
                        if card.get('code') == card_code:
                            return card, json_file.name
            except json.JSONDecodeError:
                continue
    return None, None

def query_cards():
    """查询所有卡牌信息"""
    results = {}
    missing_cards = []
    
    print("正在查询卡牌完整卡面信息...")
    print("=" * 80)
    
    for card_name, card_codes in cards_to_query:
        print(f"\n=== 查询: {card_name} ===")
        
        found = False
        for card_code in card_codes:
            card_data, source_file = find_card_file(card_code)
            if card_data:
                found = True
                results[card_name] = {
                    'data': card_data,
                    'source': source_file
                }
                
                print(f"卡牌编号: {card_code}")
                print(f"来源文件: {source_file}")
                print(f"阵营: {card_data.get('faction_name', 'Unknown')}")
                print(f"类型: {card_data.get('type_name', 'Unknown')}")
                print(f"等级: {card_data.get('level', 0)}")
                print(f"XP: {card_data.get('xp', 0)}")
                print(f"费用: {card_data.get('cost', 'N/A')}")
                print(f"槽位: {card_data.get('slot', 'None')}")
                print(f"特性: {card_data.get('traits', 'None')}")
                
                # 显示完整文本
                text = card_data.get('text', card_data.get('real_text', '暂无描述'))
                print(f"效果文本:\\n{text}")
                
                # 显示补充信息
                if card_data.get('flavor'):
                    print(f"背景文字: {card_data.get('flavor')}")
                
                if card_data.get('deck_limit'):
                    print(f"卡组限制: {card_data.get('deck_limit')}")
                    
                if card_data.get('quantity'):
                    print(f"牌组数量: {card_data.get('quantity')}")
                    
                print("-" * 40)
                break
        
        if not found:
            missing_cards.append(card_name)
            print(f"⚠️  未找到卡牌: {card_name}")
    
    # 输出查询结果
    print(f"\n{'='*80}")
    print(f"查询完成: 找到 {len(results)} 张卡牌")
    
    if missing_cards:
        print(f"未找到的卡牌 ({len(missing_cards)} 张): {', '.join(missing_cards)}")
    
    return results

def generate_md_summary(results):
    """生成Markdown格式的总结"""
    md_content = "# Tony Morgan 高优先级升级卡卡面信息\n\n"
    md_content += "**生成时间**: 2026-03-16 (基于arkhamdb-cards技能数据提取)\n\n"
    
    # 按优先级分组
    priority_groups = {
        'T0核心升级': ['Switchblade', 'Switchblade (2)', 'Leo De Luca', 'Lucky Cigarette Case', 'Lucky Cigarette Case (2)'],
        'T1强力升级': ['Reliable', 'Hard Knocks', 'Hard Knocks (4)', 'Steadfast', 'Garrote Wire'],
        'Tony签名卡': ["Tony's .38 Long Colt", 'Bounty Contracts'],
        '其他实用卡': ['Lone Wolf', 'Crystallizer of Dreams']
    }
    
    for group_name, cards in priority_groups.items():
        md_content += f"\n## {group_name}\n\n"
        
        for card_name in cards:
            if card_name in results:
                card_data = results[card_name]['data']
                
                # 基础信息
                md_content += f"### {card_name}\n\n"
                md_content += f"- **卡牌编号**: {card_data.get('code', 'N/A')}\n"
                md_content += f"- **阵营**: {card_data.get('faction_name', 'Unknown')}\n"
                md_content += f"- **类型**: {card_data.get('type_name', 'Unknown')}\n"
                md_content += f"- **等级**: {card_data.get('level', 0)} / XP: {card_data.get('xp', 0)}\n"
                md_content += f"- **费用**: {card_data.get('cost', 'N/A')}\n"
                md_content += f"- **槽位**: {card_data.get('slot', 'None')}\n"
                md_content += f"- **特性**: {card_data.get('traits', 'None')}\n"
                md_content += f"- **卡组限制**: {card_data.get('deck_limit', 1)}\n\n"
                
                # 卡牌效果
                text = card_data.get('text', card_data.get('real_text', '暂无描述'))
                md_content += f"**效果文本**:\n```\n{text}\n```\n\n"
                
                # 背景文字（如果有）
                if card_data.get('flavor'):
                    md_content += f"> {card_data.get('flavor')}\n\n"
                
                md_content += "---\n\n"
    
    # 保存到文件
    output_path = BASE_DIR.parent / "arkham-deck-builder" / "tony_morgan_card_faces.md"
    try:
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(md_content)
        print(f"\n✅ Markdown文件已生成: {output_path}")
        return output_path
    except Exception as e:
        print(f"❌ 保存Markdown文件失败: {e}")
        return None

if __name__ == "__main__":
    # 查询卡牌信息
    results = query_cards()
    
    # 生成Markdown总结
    if results:
        md_file = generate_md_summary(results)
        if md_file:
            print(f"\n请将 {md_file} 发送给用户，让用户基于完整卡面信息做选择。")
    else:
        print("\n❌ 未能查询到任何卡牌信息")