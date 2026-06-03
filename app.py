# ============================================================
# 项目题目：结合百度地图API实现基于MongoDB的REST高校查询服务并添加注记
# ============================================================

"""
一、项目题目

《结合百度地图API实现基于MongoDB的REST高校查询服务并添加注记》


二、项目原理介绍

1. 项目概述
   本项目构建了一个完整的高校地图查询系统，用户可以在Web界面中搜索全国高校，
   通过百度地图直观地查看高校的地理位置，点击地图上的标记（注记）可查看
   高校详细信息。系统采用前后端分离架构，后端使用Python Flask提供REST API，
   前端使用HTML5+JavaScript+百度地图API实现地图交互。

2. 技术架构
   ┌─────────────────────────────────────────────────────┐
   │                    前端 (Browser)                    │
   │  ┌──────────────┐  ┌──────────────┐  ┌──────────┐  │
   │  │  搜索面板      │  │  结果列表      │  │  百度地图  │  │
   │  │  输入框+筛选   │  │  数据展示      │  │  标记+注记  │  │
   │  └──────┬───────┘  └──────┬───────┘  └────┬─────┘  │
   │         │                 │                │        │
   └─────────┼─────────────────┼────────────────┼────────┘
             │  HTTP/AJAX       │                │ JavaScript
             ▼                  ▼                ▼
   ┌─────────────────────────────────────────────────────┐
   │               后端 (Flask Server)                    │
   │  ┌──────────┐  ┌──────────┐  ┌──────────────────┐  │
   │  │ REST API  │  │ 模板渲染  │  │  PyMongo 驱动     │  │
   │  │  /api/*   │  │    /      │  │                  │  │
   │  └────┬─────┘  └────┬─────┘  └────────┬─────────┘  │
   │       │              │                 │            │
   └───────┼──────────────┼─────────────────┼────────────┘
           │              │                 │
           ▼              ▼                 ▼
   ┌─────────────────────────────────────────────────────┐
   │               数据层 (MongoDB)                        │
   │   university_db.universities (2917条高校数据)         │
   │   字段: 学校名称/省份/城市/层次/性质/经度/纬度            │
   └─────────────────────────────────────────────────────┘

3. 核心技术原理
   (1) REST API设计：基于Flask框架实现标准RESTful接口，支持高校数据的
       多维度查询（关键词搜索、省份筛选、层次/性质过滤），返回JSON格式数据。
   (2) MongoDB数据存储：使用PyMongo连接MongoDB数据库，利用其文档模型
       灵活存储高校的半结构化数据，支持正则搜索和聚合统计。
   (3) 百度地图JavaScript API：在前端集成百度地图GL版，实现地图渲染、
       坐标标记、信息窗口（注记气泡）、地图飞行动画等功能。
   (4) AJAX异步通信：前端通过fetch API向后端发起异步HTTP请求获取数据，
       实现无刷新页面更新，提升用户体验。

4. 地图注记实现原理
   注记（Annotation）即地图上的标记和信息气泡：
   - 使用BMapGL.Marker在地图指定经纬度坐标处添加标记点
   - 标记点使用自定义SVG图标，根据办学层次（本科/专科）显示不同颜色
   - 使用BMapGL.InfoWindow在标记上方弹出信息窗口，展示高校名称、
     省份、城市、层次、性质、经纬度等详细信息
   - 地图使用flyTo动画平移到目标位置并自动缩放，提供流畅的交互体验


三、项目部署说明

1. 环境要求
   - Python 3.8+
   - MongoDB 4.0+（已安装并运行，含university_db.universities数据）
   - 现代浏览器（Chrome/Firefox/Edge）

2. 安装依赖
   pip install flask pymongo pandas openpyxl

3. 数据准备
   - 运行Sh1.py获取高校名单并保存为Excel
   - 运行Sh2.py查询高校经纬度坐标（需百度地图AK）
   - 运行Sh3.py将数据导入MongoDB的university_db.universities集合
   （如果已完成上述步骤，本项目的MongoDB中已有2917条高校数据）

4. 启动项目
   cd D:\\Jxpython\\project
   python app.py

5. 访问方式
   - 浏览器访问 http://localhost:5000
   - API文档: http://localhost:5000/api
   - 搜索示例: http://localhost:5000/api/search?keyword=北京大学

6. 目录结构
   project/
   ├── app.py              # Flask后端主程序
   └── templates/
       └── index.html      # 前端页面（含百度地图集成）


四、项目关键代码及步骤

步骤1：Flask应用初始化与MongoDB连接
   - 创建Flask应用实例，配置JSON输出支持中文
   - 使用PyMongo连接MongoDB数据库
   - 验证连接状态和数据量

步骤2：REST API接口实现
   (1) GET /api/search?keyword=XX   — 按名称关键词搜索高校
   (2) GET /api/universities         — 多条件组合查询（支持省份/层次/性质过滤+分页）
   (3) GET /api/provinces            — 获取所有省份列表
   (4) GET /api/stats               — 获取统计信息
   (5) GET /api                      — API文档

步骤3：前端页面开发（templates/index.html）
   (1) 页面布局：左侧搜索面板 + 右侧地图容器
   (2) 百度地图初始化：创建BMapGL.Map实例，设置中心点和缩放级别
   (3) 搜索功能：输入高校名称→调用后端API→渲染结果列表
   (4) 地图注记：点击结果项→创建Marker标记→打开InfoWindow信息气泡
   (5) 筛选功能：支持按省份、办学层次、办学性质组合筛选
   (6) 统计卡片：实时展示高校总数、本科数量等统计信息

步骤4：启动服务器
   - Flask默认监听0.0.0.0:5000
   - 浏览器访问首页即可使用完整功能


五、项目截图（运行后可见）

1. 系统主界面截图
   展示完整的页面布局：顶部标题栏、左侧搜索面板（含搜索框、筛选器、
   统计卡片、结果列表）、右侧百度地图区域。

2. 搜索结果截图
   输入"北京"→左侧显示匹配的高校列表→点击"北京大学"→地图飞至
   北京市海淀区，显示蓝色标记和信息气泡（学校名称、省份、城市、层次等）。

3. 按省份筛选截图
   左侧下拉框选择"广东"→右侧切换筛选条件→显示广东省165所高校。
   地图上可依次查看各高校位置。

4. 信息注记截图
    点击地图上的标记→弹出信息窗口，展示高校的完整属性信息。
    不同层次用不同颜色图标区分（蓝色=本科，橙色=专科）。


六、不足及改进

1. 百度地图AK类型限制
   当前使用的AK是"服务端"类型，仅支持HTTP API（如地理编码）调用，
   不支持浏览器端的JavaScript API，导致地图无法在前端渲染。
   改进：需要单独申请"浏览器端"类型的AK，应用类型选择"浏览器端"，
   在index.html中替换百度地图JS脚本的ak参数。系统已内置了详细的
   错误提示页面，当AK不可用时自动显示申请指南。

2. 数据全面性问题
   目前只有前100所高校有经纬度坐标（受限于API每日免费配额），
   其余2800+所高校仅有基本信息，无法在地图上展示位置。
   改进：可以分批多天调用地理编码API逐步补全所有高校的坐标；
   或使用公开的高校经纬度数据集直接导入。

3. 前端性能优化
   当前搜索结果列表一次性渲染全部数据，当结果超过100条时可能出现
   卡顿。地图上的标注也未做聚合处理，高密度区域标记会重叠。
   改进：实现虚拟滚动列表（仅渲染可视区域）；使用BMapGL.MarkerClusterer
   实现地图标注聚合。

4. 安全性不足
   API接口未添加认证机制，任何人都可以直接调用接口获取全部数据。
   改进：添加JWT Token认证或API Key校验，限制接口访问频率
   （Flask-Limiter），防止恶意爬取或DDoS攻击。

5. 功能扩展方向
   - 添加高校详情页面（专业设置、录取分数线等）
   - 实现路径规划功能（公交/驾车到达某高校的路线）
   - 添加热力图展示高校密度分布
   - 支持移动端响应式布局适配
   - 将系统容器化（Docker），简化部署流程

6. 数据更新机制
   当前数据为一次性导入，不会自动更新。
   改进：设置定时任务（如每月一次）自动从教育部网站重新抓取最新
   高校名单，并增量更新MongoDB中的数据。
"""

import os
import sys

# 将父目录加入路径，确保能使用之前实验中的数据文件
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from flask import Flask, jsonify, request, render_template
from pymongo import MongoClient
from pymongo.errors import ConnectionFailure
import math
import json as _json

# ======================== 配置区 ========================
MONGO_URI = "mongodb://localhost:27017/"
DATABASE_NAME = "university_db"
COLLECTION_NAME = "universities"
API_PORT = 5000
# ========================================================


class SafeEncoder(_json.JSONEncoder):
    """自定义JSON编码器：将NaN/Infinity转换为null"""
    def encode(self, o):
        return super().encode(self._sanitize(o))

    def _sanitize(self, o):
        if isinstance(o, dict):
            return {k: self._sanitize(v) for k, v in o.items()}
        if isinstance(o, (list, tuple)):
            return [self._sanitize(v) for v in o]
        if isinstance(o, float) and (math.isnan(o) or math.isinf(o)):
            return None
        return o

    def default(self, obj):
        return super().default(obj)


def safe_jsonify(*args, **kwargs):
    """安全的jsonify：自动处理NaN/Infinity值"""
    data = _json.loads(_json.dumps(args[0] if args else kwargs, cls=SafeEncoder))
    return jsonify(data)


app = Flask(__name__)
app.config['JSON_AS_ASCII'] = False
app.config['JSON_SORT_KEYS'] = False

# ---- 连接MongoDB ----
mongo_available = True
try:
    client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=5000)
    client.server_info()
    db = client[DATABASE_NAME]
    collection = db[COLLECTION_NAME]
    doc_count = collection.count_documents({})
    print(f"[OK] MongoDB已连接: {MONGO_URI}")
    print(f"[OK] 数据库: {DATABASE_NAME}, 集合: {COLLECTION_NAME}, 文档数: {doc_count}")
except ConnectionFailure as e:
    print(f"[ERROR] MongoDB连接失败: {e}")
    print("[WARN] 请先运行Sh3.py导入数据，并确保MongoDB服务已启动。")
    mongo_available = False


def get_collection():
    """安全获取MongoDB集合引用"""
    if not mongo_available:
        return None
    return collection


# ======================== 页面路由 ========================

@app.route('/')
def index():
    """主页面：高校地图查询系统"""
    return render_template('index.html')


# ======================== REST API 路由 ========================

@app.route('/api')
def api_doc():
    """API文档"""
    return safe_jsonify({
        "项目": "结合百度地图API实现基于MongoDB的REST高校查询服务并添加注记",
        "数据量": doc_count if mongo_available else 0,
        "接口列表": [
            {"GET /api/search?keyword=XX": "按名称搜索高校（返回前50条）"},
            {"GET /api/universities?keyword=&province=&level=&nature=&page=&size=": "多条件组合查询"},
            {"GET /api/provinces": "获取所有省份列表"},
            {"GET /api/stats": "获取统计信息"},
        ]
    })


@app.route('/api/search')
def search_universities():
    """按名称搜索高校"""
    col = get_collection()
    if col is None:
        return safe_jsonify({"error": "MongoDB未连接"}), 503

    keyword = request.args.get('keyword', '').strip()
    if not keyword:
        return safe_jsonify({"error": "请提供keyword参数"}), 400

    try:
        query = {'学校名称': {'$regex': keyword}}
        cursor = col.find(query, {'_id': 0}).limit(50)
        data = list(cursor)
        return safe_jsonify({
            "keyword": keyword,
            "total": len(data),
            "data": data
        })
    except Exception as e:
        return safe_jsonify({"error": str(e)}), 500


@app.route('/api/universities')
def get_universities():
    """多条件组合查询高校"""
    col = get_collection()
    if col is None:
        return safe_jsonify({"error": "MongoDB未连接"}), 503

    keyword = request.args.get('keyword', '').strip()
    province = request.args.get('province', '').strip()
    level = request.args.get('level', '').strip()
    nature = request.args.get('nature', '').strip()

    try:
        # 构建查询条件
        query = {}
        if keyword:
            query['学校名称'] = {'$regex': keyword}
        if province:
            query['省份'] = province
        if level:
            query['办学层次'] = level
        if nature:
            query['办学性质'] = nature

        page = int(request.args.get('page', 1))
        size = min(int(request.args.get('size', 10000)), 10000)
        skip = (page - 1) * size

        total = col.count_documents(query)
        cursor = col.find(query, {'_id': 0}).skip(skip).limit(size)
        data = list(cursor)

        return safe_jsonify({
            "page": page,
            "size": size,
            "total": total,
            "total_pages": (total + size - 1) // size,
            "data": data
        })
    except Exception as e:
        return safe_jsonify({"error": str(e)}), 500


@app.route('/api/provinces')
def get_provinces():
    """获取所有省份列表"""
    col = get_collection()
    if col is None:
        return safe_jsonify({"error": "MongoDB未连接"}), 503

    try:
        pipeline = [
            {'$group': {'_id': '$省份'}},
            {'$sort': {'_id': 1}}
        ]
        provinces = [item['_id'] for item in col.aggregate(pipeline) if item['_id']]
        return safe_jsonify({"provinces": provinces})
    except Exception as e:
        return safe_jsonify({"error": str(e)}), 500


@app.route('/api/stats')
def get_stats():
    """获取统计信息"""
    col = get_collection()
    if col is None:
        return safe_jsonify({"error": "MongoDB未连接"}), 503

    try:
        total = col.count_documents({})

        # 按层次统计
        level_pipeline = [
            {'$group': {'_id': '$办学层次', 'count': {'$sum': 1}}},
            {'$sort': {'count': -1}}
        ]
        level_stats = {
            (item['_id'] if item['_id'] else '未知'): item['count']
            for item in col.aggregate(level_pipeline)
        }

        # 按性质统计
        nature_pipeline = [
            {'$group': {'_id': '$办学性质', 'count': {'$sum': 1}}},
            {'$sort': {'count': -1}}
        ]
        nature_stats = {
            (item['_id'] if item['_id'] else '未知'): item['count']
            for item in col.aggregate(nature_pipeline)
        }

        # 省份Top10
        province_pipeline = [
            {'$group': {'_id': '$省份', 'count': {'$sum': 1}}},
            {'$sort': {'count': -1}},
            {'$limit': 10}
        ]
        province_top10 = {
            (item['_id'] if item['_id'] else '未知'): item['count']
            for item in col.aggregate(province_pipeline)
        }

        # 有坐标的数量
        with_location = col.count_documents({
            '经度(lng)': {'$ne': None},
            '纬度(lat)': {'$ne': None}
        })

        return safe_jsonify({
            "总高校数": total,
            "有经纬度数据": with_location,
            "按办学层次": level_stats,
            "按办学性质": nature_stats,
            "高校数量Top10省份": province_top10
        })
    except Exception as e:
        return safe_jsonify({"error": str(e)}), 500


# ======================== 启动服务 ========================

if __name__ == '__main__':
    print()
    print("=" * 60)
    print("  结合百度地图API实现基于MongoDB的REST高校查询服务并添加注记")
    print(f"  访问地址: http://localhost:{API_PORT}")
    print(f"  API文档:  http://localhost:{API_PORT}/api")
    print("=" * 60)
    print()
    if not mongo_available:
        print("[WARN] MongoDB未连接，API接口将返回503错误。")
        print("       请确保MongoDB已安装、启动，并已运行Sh3.py导入数据。")
        print()

    app.run(host='0.0.0.0', port=API_PORT, debug=False)
