# 全国高校地图查询系统

基于 MongoDB + Flask + 百度地图API 的全国高校信息查询与地图标注系统。

## 功能特性

- 全国2917所高校数据（含名称、省份、城市、层次、性质、经纬度坐标）
- 百度地图可视化：搜索高校 → 地图飞行动画定位 → 标记+气泡注记
- 多条件筛选：按省份、办学层次、办学性质组合查询
- RESTful API：支持关键词搜索、分页、统计接口

## 技术栈

| 组件 | 技术 |
|------|------|
| 后端 | Python Flask |
| 数据库 | MongoDB |
| 地图 | 百度地图JavaScript API (WebGL) |
| 数据爬取 | requests + BeautifulSoup + pandas |
| API调用 | 百度地图地理编码API |

## 项目结构

```
project/
├── app.py              # Flask后端主程序（REST API + 页面路由）
├── refix_coords.py     # 补全高校经纬度坐标脚本
├── fill_coords.py      # 早期坐标补全脚本
├── templates/
│   └── index.html      # 前端页面（百度地图 + 搜索 + 注记）
├── .gitignore
└── README.md
```

## 快速开始

### 1. 环境要求

- Python 3.8+
- MongoDB（已安装并运行）

### 2. 安装依赖

```bash
pip install flask pymongo requests beautifulsoup4 pandas openpyxl
```

### 3. 数据准备

```bash
# 爬取高校名单（生成Excel）
cd ..
python Sh1.py

# 查询经纬度坐标
python Sh2.py

# 导入MongoDB
python Sh3.py

# 补全剩余高校坐标（约7分钟）
cd project
python refix_coords.py
```

### 4. 启动服务

```bash
cd project
python app.py
```

浏览器访问 http://localhost:5000

## API接口

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | /api/universities?keyword=&province=&level=&nature= | 多条件查询 |
| GET | /api/search?keyword=XX | 按名称搜索 |
| GET | /api/provinces | 获取省份列表 |
| GET | /api/stats | 统计信息 |
| GET | / | 系统主页 |

## 百度地图AK说明

- 前端 `index.html` 中的 `ak=` 参数需使用**浏览器端**类型的AK
- 后端 `refix_coords.py` 中的地理编码使用**服务端**类型的AK
- 申请地址：https://lbsyun.baidu.com/apiconsole/key

## 数据来源

- 高校名单：大学生必备网（教育部数据）
- 坐标数据：百度地图地理编码API
- 共收录2917所全国普通高等学校
