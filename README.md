# Kindle Screenshot Tool

Kindleアプリで1ページずつ自動でページをめくりながらスクリーンショットを撮影するPythonツールです。

## 機能

- 指定したページ数分、自動でスクリーンショットを撮影
- ページめくりを自動化（右矢印/左矢印/スペースキー対応）
- タイムスタンプ付きフォルダで保存を整理
- 画面全体または指定領域のキャプチャに対応
- コマンドラインオプションで柔軟に設定可能

## 必要環境

- Python 3.7以上
- Windows / macOS / Linux（X11）

## インストール

```bash
pip install -r requirements.txt
```

または直接インストール:

```bash
pip install pyautogui pillow
```

### macOSの場合

macOSでは、システム環境設定 > セキュリティとプライバシー > プライバシー > アクセシビリティ で、ターミナル（またはIDEなど）にアクセス許可を与える必要があります。

### Linuxの場合

```bash
# Ubuntu/Debian
sudo apt-get install python3-tk python3-dev scrot

# Fedora
sudo dnf install python3-tkinter
```

## 使い方

### 基本的な使い方

1. Kindleアプリを開き、撮影したい本の最初のページを表示
2. ターミナルでスクリプトを実行
3. 5秒以内にKindleアプリをクリックしてアクティブにする

```bash
python kindle_screenshot.py
```

### コマンドラインオプション

| オプション | 短縮形 | 説明 | デフォルト |
|-----------|--------|------|-----------|
| `--pages` | `-n` | 撮影するページ数 | 10 |
| `--delay` | `-d` | ページめくり後の待機秒数 | 0.5 |
| `--output` | `-o` | 保存先ディレクトリ | kindle_screenshots |
| `--prefix` | `-p` | ファイル名プレフィックス | page |
| `--start-delay` | `-s` | 開始前の待機秒数 | 5 |
| `--key` | `-k` | ページめくりキー (right/left/space/pagedown/pageup) | right |
| `--region` | `-r` | スクリーンショット領域 (x,y,width,height) | 全画面 |

### 使用例

```bash
# 50ページを撮影
python kindle_screenshot.py -n 50

# 100ページを1秒間隔で撮影（重い本向け）
python kindle_screenshot.py -n 100 -d 1.0

# my_bookフォルダに200ページを保存
python kindle_screenshot.py -o my_book -n 200

# 左矢印キーでページめくり（逆順撮影）
python kindle_screenshot.py --key left

# 特定の領域のみ撮影（x=100, y=100, 幅800, 高さ600）
python kindle_screenshot.py -r 100,100,800,600

# 開始前の待機時間を10秒に設定
python kindle_screenshot.py -s 10
```

## 出力

スクリーンショットは以下の構造で保存されます:

```
kindle_screenshots/
└── 20240103_143025/     # 実行日時のフォルダ
    ├── page_0001.png
    ├── page_0002.png
    ├── page_0003.png
    └── ...
```

## トラブルシューティング

### ページがめくれない場合

- Kindleアプリがアクティブ（最前面）になっているか確認
- `--delay` オプションで待機時間を長くしてみる
- 別のページめくりキーを試す（`--key space` など）

### スクリーンショットが取れない場合

- macOS: アクセシビリティの権限を確認
- Linux: `scrot` がインストールされているか確認

### 途中で止めたい場合

`Ctrl + C` で中断できます。それまでに撮影した画像は保存されています。

## 注意事項

- このツールは個人利用を目的としています
- 著作権で保護されたコンテンツの使用には十分ご注意ください
- Kindleの利用規約を遵守してご使用ください

## ライセンス

MIT License
