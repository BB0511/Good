import re, json, urllib.request

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    return urllib.request.urlopen(req, timeout=20).read().decode("utf-8", "ignore")

def valid(n, b):
    return len(set(n)) == 6 and all(1 <= x <= 45 for x in n + [b]) and b not in n

def src1(r):
    j = json.loads(get("https://www.dhlottery.co.kr/common.do?method=getLottoNumber&drwNo=%d" % r))
    if j.get("returnValue") != "success":
        return None
    return [int(j["drwtNo%d" % i]) for i in range(1, 7)], int(j["bnusNo"])

def src2(r):
    t = re.sub(r"<[^>]+>", " ", get("https://pyony.com/lotto/rounds/%d/" % r))
    m = re.search(r"%d회\s*\(\d{4}년[^)]*\)\s*((?:\d{1,2}\s+){6}\d{1,2})(?!\d)" % r, t)
    if not m:
        return None
    v = list(map(int, m.group(1).split()))
    return v[:6], v[6]

def main(sources=(src1, src2)):
    page = open("index.html", encoding="utf-8").read()
    m = re.search(r"var data=\{.*?\};", page, re.S)
    s = m.group(0)
    last = max(int(x) for x in re.findall(r"(?:^|[{,])(\d+):\[", s))
    add, r = [], last + 1
    while r < last + 60:
        res = None
        for f in sources:
            try:
                res = f(r)
                if res and valid(res[0], res[1]):
                    break
                res = None
            except Exception as e:
                print(f.__name__, r, "실패:", e)
        if not res:
            break
        add.append((r, sorted(res[0]) + [res[1]]))
        print("추가:", r)
        r += 1
    if add:
        ins = "".join(",%d:[%s]" % (k, ",".join(map(str, v))) for k, v in add)
        i = s.rindex("};")
        s = s[:i] + ins + s[i:]
        page = page[:m.start()] + s + page[m.end():]
        open("index.html", "w", encoding="utf-8").write(page)
    else:
        print("새 회차 없음 (마지막 회차: %d)" % last)

if __name__ == "__main__":
    main()
