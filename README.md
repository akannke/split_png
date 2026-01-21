# split_horizontal.py

PNG画像を**水平（上下）に2分割**して、`*_top.png` と `*_bottom.png` を生成するCLIツールです。  
入力は **PNGファイル1枚**でも **ディレクトリ一括**でもOK。

- 分割位置は **ピクセル指定**（`--y`）または **比率指定**（`--ratio`）のどちらか（排他）
- ディレクトリ入力では `--recursive` でサブフォルダも対象にできます
- 出力はデフォルトで `out/` 以下に保存されます（必要なら元のフォルダ構造も保持）

---

## Requirements

- Python 3.9+（`Path.is_relative_to` を使用）
- Pillow

---

## Install

`uv` を使う場合:

```bash
uv add pillow
Usage
実行形式:

bash
コードをコピーする
uv run python split_horizontal.py <input> --y <pixels> [options...]
uv run python split_horizontal.py <input> --ratio <ratio> [options...]
<input> は以下のどちらでもOK:

input.png のような PNGファイル

imgs/ のような PNGが入ったディレクトリ

Examples
1) PNG 1枚を上から800pxで分割
bash
コードをコピーする
uv run python split_horizontal.py input.png --y 800
出力（デフォルト）:

out/input_top.png

out/input_bottom.png

2) PNG 1枚を高さの50%で分割
bash
コードをコピーする
uv run python split_horizontal.py input.png --ratio 0.5
3) ディレクトリ直下のPNGを一括分割（再帰なし）
bash
コードをコピーする
uv run python split_horizontal.py imgs --y 800
対象: imgs/*.png

4) サブディレクトリも含めて一括分割（再帰あり）
bash
コードをコピーする
uv run python split_horizontal.py imgs --y 800 --recursive
対象: imgs/**/*.png
出力は out/ 配下に同じフォルダ構造で保存されます。

例:

入力: imgs/a/b.png

出力: out/a/b_top.png, out/a/b_bottom.png

Options
--out <dir>
出力先ディレクトリ（default: out）

--y <int>（--ratio と排他）
上端からの分割位置（px）。有効範囲: 1 <= y <= h-1

--ratio <float>（--y と排他）
上端からの分割位置を比率で指定。推奨範囲: 0.0 < ratio < 1.0
※ ratio=0.0 や 1.0 は y=0 / y=h になりエラーになります

--suffix-top <str>
上側画像のファイル名サフィックス（default: _top）

--suffix-bottom <str>
下側画像のファイル名サフィックス（default: _bottom）

--recursive
ディレクトリ入力時にサブフォルダも対象にする

Notes / Pitfalls
--y は画像の高さ h に対して 1〜h-1 で指定してください（0やhは不可）

--ratio は 0.0 < ratio < 1.0 を推奨します（0.0/1.0はエラーになります）

ディレクトリ処理の対象は PNGのみ（*.png / **/*.png）

出力は常に PNG（*_top.png / *_bottom.png）
