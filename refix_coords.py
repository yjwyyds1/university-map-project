"""
重新查询所有高校经纬度（带城市+省份上下文，提高准确性）
"""
import requests
import time
from pymongo import MongoClient

MONGO_URI = "mongodb://localhost:27017/"
DB = "university_db"
COL = "universities"
AK = "xXncpVr9ubseUCKnVVIRJmlryiWyLWqJ"
DELAY = 0.15


def geocode(address, ak):
    url = "http://api.map.baidu.com/geocoding/v3/"
    params = {'address': address, 'output': 'json', 'ak': ak}
    try:
        r = requests.get(url, params=params, timeout=10)
        if r.status_code != 200:
            return None, None
        d = r.json()
        if d.get('status') == 0:
            loc = d['result']['location']
            return loc['lng'], loc['lat']
    except:
        pass
    return None, None


def main():
    client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=5000)
    client.server_info()
    db = client[DB]
    col = db[COL]

    # 读取所有高校（带省份和城市）
    docs = list(col.find({}, {'学校名称': 1, '省份': 1, '城市': 1, '_id': 1}))
    total = len(docs)
    print(f"共 {total} 所高校，开始重新查询经纬度")
    print(f"预计耗时 {total * DELAY:.0f} 秒\n")

    success = 0
    fail = 0

    for i, doc in enumerate(docs):
        name = doc.get('学校名称', '')
        city = doc.get('城市', '')
        province = doc.get('省份', '')

        # 构造带上下文的地址，提高准确率
        city = str(city) if city is not None and city == city else ''
        province = str(province) if province is not None and province == province else ''
        name = str(name) if name is not None else ''

        if city and city != province:
            addr = city + name
        elif province:
            addr = province + name
        else:
            addr = name

        print(f"[{i + 1}/{total}] {name} ({addr[:20]}...) ", end='', flush=True)

        lng, lat = geocode(addr, AK)

        # 如果失败，退而求其次用省份+名称
        if lng is None:
            if province and addr != province + name:
                addr2 = province + name
                lng, lat = geocode(addr2, AK)
                if lng is None:
                    lng, lat = geocode(name, AK)

        if lng is not None and lat is not None:
            col.update_one(
                {'_id': doc['_id']},
                {'$set': {'经度(lng)': lng, '纬度(lat)': lat}}
            )
            print(f"OK ({lng:.4f}, {lat:.4f})")
            success += 1
        else:
            print("FAIL")
            fail += 1

        time.sleep(DELAY)

    print(f"\n完成！成功: {success}, 失败: {fail}")
    client.close()


if __name__ == '__main__':
    main()
