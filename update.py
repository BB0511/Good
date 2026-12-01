import argparse
import html
import json
import os
import re
import stat
import sys
import tempfile
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path


KST = timezone(timedelta(hours=9))
FIRST_DRAW = datetime(2002, 12, 7, 20, 45, tzinfo=KST)

DATA_PATTERN = re.compile(
    r"\b(?:const|let|var)\s+"
    r"(?P<name>INITIAL_DATA|data)\s*=\s*"
    r"(?P<object>\{.*?\})\s*;",
    re.S,
)


def get(url):
    request = urllib.request.Request(
        url,
        headers={
            "User-Agent": "Mozilla/5.0",
            "Accept": "application/json,text/html;q=0.9,*/*;q=0.8",
        },
    )
    with urllib.request.urlopen(request, timeout=20) as response:
        raw = response.read()
        encoding = response.headers.get_content_charset() or "utf-8"
    return raw.decode(encoding, errors="replace")


def valid(numbers, bonus):
    return (
        isinstance(numbers, (list, tuple))
        and len(numbers) == 6
        and all(type(value) is int for value in list(numbers) + [bonus])
        and len(set(numbers)) == 6
        and all(1 <= value <= 45 for value in list(numbers) + [bonus])
        and bonus not in numbers
    )


def src1(round_number):
    url = (
        "https://www.dhlottery.co.kr/common.do
