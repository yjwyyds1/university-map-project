"""
补全所有高校的经纬度坐标
从MongoDB中读取缺少经纬度的高校，调用百度地图API查询，更新回MongoDB
"""
import requests
import time
from pymongo import MongoClient
from pymongo.errors import ConnectionFailure

MONGO_URI = "mongodb://localhost:27017/"
DATABASE_NAME = "university_db"
COLLECTION_NAME = "universities"
API_KEY = "xXncpVr9ubseUCKnVVIRJmlryiWyLWqJ"
REQUEST_DELAY = 0.1  # 每次请求间隔秒

def get_location(address, ak):
    url = "http://api.map.baidu.com/geocoding/v3/"
    params = {'address': address, 'output': 'json', 'ak': ak}
    try:
        resp = requests.get(url, params=params, timeout=10)
        if resp.status_code != 200:
            return None, None
        data = resp.json()
        if data.get('status') == 0:
            loc = data['result']['location']
            return loc['lng'], loc['lat']
    except:
        pass
    return None, None

def main():
    try:
        client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=5000)
        client.server_info()
    except ConnectionFailure as e:
        print(f"MongoDB连接失败: {e}")
        return

    db = client[DATABASE_NAME]
    col = db[COLLECTION_NAME]

    total = col.count_documents({})
    missing = col.count_documents({
        '$or': [
            {'经度(lng)': None},
            {'纬度(lat)': None},
            {'经度(lng)': {'$type': 'double'}, '经度(lng)': float('nan')},
        ]
    })

    print(f"总高校数: {total}")

    # 找缺少坐标的全部高校
    cursor = col.find({'$or': [
        {'经度(lng)': None},
        {'纬度(lat)': None},
    ]}, {'学校名称': 1, '经度(lng)': 1, '纬度(lat)': 1})

    to_update = []
    for doc in cursor:
        if doc.get('经度(lng)') is None or doc.get('纬度(lat)') is None:
            to_update.append(doc['学校名称'])
    # 也检查 NaN 情况
    cursor2 = col.find({'经度(lng)': {'$type': 'double'}})
    for doc in cursor2:
        import math
        lng = doc.get('经度(lng)')
        if lng is not None and isinstance(lng, float) and math.isnan(lng):
            if doc['学校名称'] not in to_update:
                to_update.append(doc['学校名称'])

    print(f"需要补全坐标的高校: {len(to_update)} 所")
    if len(to_update) == 0:
        print("所有高校已有坐标！")
        return

    print(f"预计耗时约 {len(to_update) * REQUEST_DELAY:.0f} 秒")
    print("-" * 50)

    success = 0
    fail = 0

    for i, name in enumerate(to_update):
        print(f"[{i + 1}/{len(to_update)}] {name} ... ", end='', flush=True)
        lng, lat = get_location(name, API_KEY)
        if lng and lat:
            col.update_one(
                {'学校名称': name},
                {'$set': {'经度(lng)': lng, '纬度(lat)': lat}}
            )
            print(f"OK ({lng:.4f}, {lat:.4f})")
            success += 1
        else:
            print("失败")
            fail += 1
        time.sleep(REQUEST_DELAY)

    print("-" * 50)
    print(f"完成！成功: {success}, 失败: {fail}")
    final_count = col.count_documents({
        '经度(lng)': {'$ne': None},
        '纬度(lat)': {'$ne': None}
    })
    print(f"当前有坐标的高校数: {final_count}/{total}")
    client.close()


if __name__ == '__main__':
    main()
