from flask import Flask, jsonify, request, render_template
import os
from data_manager import DataManager
from progress_tracker import ProgressTracker

app = Flask(__name__)
app.config['JSON_AS_ASCII'] = False  # 支持 UTF-8

# 初始化数据管理器
dm = DataManager()


@app.route('/')
def index():
    """主页"""
    return render_template('index.html')


@app.route('/api/products', methods=['GET'])
def get_products():
    """获取所有商品"""
    products = dm.get_products()
    return jsonify({
        'success': True,
        'data': products
    })


@app.route('/api/products', methods=['POST'])
def add_product():
    """添加商品"""
    data = request.json
    product_name = data.get('name')
    product_url = data.get('url')

    if not product_name or not product_url:
        return jsonify({
            'success': False,
            'error': '缺少商品名称或 URL'
        }), 400

    if 'id=' not in product_url:
        return jsonify({
            'success': False,
            'error': '商品 URL 必须包含 id 参数'
        }), 400

    if dm.add_product(product_name, product_url):
        return jsonify({
            'success': True,
            'message': f'商品已添加: {product_name}'
        })
    else:
        return jsonify({
            'success': False,
            'error': '商品已存在'
        }), 400


@app.route('/api/products', methods=['DELETE'])
def delete_product():
    """删除商品"""
    data = request.json
    product_url = data.get('url')

    if not product_url:
        return jsonify({
            'success': False,
            'error': '缺少商品 URL'
        }), 400

    if dm.delete_product(product_url):
        return jsonify({
            'success': True,
            'message': '商品已删除'
        })
    else:
        return jsonify({
            'success': False,
            'error': '商品不存在'
        }), 404


@app.route('/api/products/clear', methods=['POST'])
def clear_products():
    """清空所有商品"""
    try:
        os.remove(dm.data_file)
        return jsonify({
            'success': True,
            'message': '所有数据已清空'
        })
    except FileNotFoundError:
        return jsonify({
            'success': True,
            'message': '没有数据可清空'
        })


@app.route('/api/products/<path:product_url>/reviews', methods=['GET'])
def get_product_reviews(product_url):
    """获取商品的评论"""
    reviews = dm.get_reviews(product_url)
    return jsonify({
        'success': True,
        'data': reviews
    })


@app.route('/api/health', methods=['GET'])
def health():
    """健康检查"""
    return jsonify({
        'status': 'ok',
        'version': '2.0',
        'message': '淘宝差评监控 API 运行正常'
    })


if __name__ == '__main__':
    # 检查是否在 templates 目录中运行
    if not os.path.exists('templates'):
        # 如果不在项目目录中，尝试找到模板目录
        script_dir = os.path.dirname(os.path.abspath(__file__))
        template_dir = os.path.join(script_dir, 'templates')
        if os.path.exists(template_dir):
            app.template_folder = template_dir

    app.run(host='0.0.0.0', port=5000, debug=True)
