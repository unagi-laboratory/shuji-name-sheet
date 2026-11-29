"""template.html にフォントを埋め込んで index.html を生成する。

使い方:
    python3 build.py

事前準備（YujiSyuku-Regular.woff2 が無い場合）:
    1. https://github.com/google/fonts/tree/main/ofl/yujisyuku から
       YujiSyuku-Regular.ttf を取得する
    2. fonttools（brotli付き）で woff2 に変換する
         pip install "fonttools[woff]"
         python3 -c "from fontTools.ttLib import TTFont; f=TTFont('YujiSyuku-Regular.ttf'); f.flavor='woff2'; f.save('YujiSyuku-Regular.woff2')"
    （既存の index.html から取り出すこともできる: base64 部分をデコードする）

フォントのライセンス（OFL.txt）は公開時に必ず同梱すること。
"""
import base64
from pathlib import Path

HERE = Path(__file__).resolve().parent
TEMPLATE = HERE / "template.html"
FONT = HERE / "YujiSyuku-Regular.woff2"
OUT = HERE / "index.html"
PLACEHOLDER = "__FONT_BASE64__"


def main():
    src = TEMPLATE.read_bytes().decode("utf-8")
    if src.count(PLACEHOLDER) != 1:
        raise SystemExit(f"{TEMPLATE.name} に {PLACEHOLDER} がちょうど1つ必要です")
    if not FONT.exists():
        raise SystemExit(f"{FONT.name} がありません。build.py 先頭の手順で用意してください")
    b64 = base64.b64encode(FONT.read_bytes()).decode("ascii")
    OUT.write_bytes(src.replace(PLACEHOLDER, b64).encode("utf-8"))
    print(f"{OUT.name} を生成しました（{OUT.stat().st_size:,} バイト）")


if __name__ == "__main__":
    main()
