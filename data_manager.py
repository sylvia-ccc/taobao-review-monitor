# -*- coding: utf-8 -*-
"""
数据管理模块
负责差评数据的存储和加载
"""

import json
import os
from datetime import datetime
from typing import Dict, List, Optional

DATA_FILE = "reviews.json"

# 负面关键词列表
NEGATIVE_KEYWORDS = [
    "垃圾", "失望", "后悔", "差", "不好", "千万别买", "不推荐",
    "质量差", "退货", "退货", "垃圾", "智商税", "骗子", "假货",
    "不值", "浪费", "坑", "太差", "一般", "凑合", "不行"
]


class DataManager:
    """数据管理器"""

    def __init__(self, data_file: str = DATA_FILE):
        self.data_file = data_file
        self.data = self._load_data()

    def _load_data(self) -> Dict:
        """加载数据"""
        if not os.path.exists(self.data_file):
            return {}

        try:
            with open(self.data_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        except (json.JSONDecodeError, IOError):
            return {}

    def _save_data(self):
        """保存数据"""
        try:
            with open(self.data_file, 'w', encoding='utf-8') as f:
                json.dump(self.data, f, ensure_ascii=False, indent=2)
            return True
        except IOError:
            return False

    def add_product(self, product_name: str, product_url: str) -> bool:
        """添加商品"""
        if product_url in self.data:
            print(f"⚠️ 商品已存在: {product_name}")
            return False

        self.data[product_url] = {
            "product_name": product_name,
            "product_url": product_url,
            "reviews": [],
            "last_check": None
        }

        if self._save_data():
            print(f"✅ 商品已添加: {product_name}")
            return True
        return False

    def get_products(self) -> List[Dict]:
        """获取所有商品"""
        return [
            {
                "name": data["product_name"],
                "url": url,
                "reviews_count": len(data["reviews"]),
                "last_check": data["last_check"]
            }
            for url, data in self.data.items()
        ]

    def get_reviews(self, product_url: str) -> List[Dict]:
        """获取商品的所有评论"""
        if product_url not in self.data:
            return []
        return self.data[product_url]["reviews"]

    def add_reviews(self, product_url: str, new_reviews: List[Dict]) -> int:
        """添加新评论，返回新差评数量"""
        if product_url not in self.data:
            return 0

        existing_reviews = self.data[product_url]["reviews"]
        existing_ids = {r["id"] for r in existing_reviews}

        new_negative_reviews = []
        added_count = 0

        for review in new_reviews:
            # 检查是否已存在
            if review["id"] in existing_ids:
                continue

            # 添加评论
            existing_reviews.append(review)
            added_count += 1

            # 如果是差评且未通知，加入通知列表
            if review.get("is_negative") and not review.get("notified", False):
                new_negative_reviews.append(review)
                review["notified"] = True  # 标记为已通知

        # 更新最后检查时间
        self.data[product_url]["last_check"] = datetime.now().isoformat()

        self._save_data()

        return len(new_negative_reviews)

    def mark_notified(self, product_url: str, review_id: str) -> bool:
        """标记评论为已通知"""
        if product_url not in self.data:
            return False

        for review in self.data[product_url]["reviews"]:
            if review["id"] == review_id:
                review["notified"] = True
                self._save_data()
                return True

        return False

    def delete_product(self, product_url: str) -> bool:
        """删除商品"""
        if product_url in self.data:
            del self.data[product_url]
            if self._save_data():
                print(f"✅ 商品已删除")
                return True
        return False

    def is_negative(self, content: str, rating: int) -> bool:
        """判断是否为差评"""
        # 1-2 星直接算差评
        if rating <= 2:
            return True

        # 3 星检查是否有负面关键词
        if rating == 3:
            content_lower = content.lower()
            for keyword in NEGATIVE_KEYWORDS:
                if keyword in content_lower:
                    return True

        return False


# 测试代码
if __name__ == "__main__":
    dm = DataManager("test_reviews.json")

    # 测试添加商品
    dm.add_product("测试商品", "https://item.taobao.com/item.htm?id=12345")

    # 测试获取商品列表
    products = dm.get_products()
    print("商品列表:", products)

    # 测试添加评论
    test_reviews = [
        {
            "id": "1",
            "user": "用户A",
            "rating": 1,
            "content": "太差了，垃圾产品",
            "date": "2026-03-13",
            "is_negative": True,
            "notified": False
        }
    ]
    count = dm.add_reviews("https://item.taobao.com/item.htm?id=12345", test_reviews)
    print(f"新差评数: {count}")

    # 测试获取评论
    reviews = dm.get_reviews("https://item.taobao.com/item.htm?id=12345")
    print(f"评论总数: {len(reviews)}")

    # 清理测试文件
    if os.path.exists("test_reviews.json"):
        os.remove("test_reviews.json")
