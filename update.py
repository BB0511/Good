def src1(r):
    url = (
        "https://www.dhlottery.co.kr/common.do"
        "?method=getLottoNumber&drwNo=%d"
    ) % r
    j = json.loads(get(url))
    if j.get("returnValue") != "success":
        return None
    if int(j.get("drwNo", -1)) != r:
        raise ValueError("응답 회차가 요청한 회차와 다릅니다.")
    numbers = [int(j["drwtNo%d" % i]) for i in range(1, 7)]
    bonus = int(j["bnusNo"])
    return numbers, bonus
