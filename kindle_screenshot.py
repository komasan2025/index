#!/usr/bin/env python3
"""
Kindle Screenshot Automation Tool
Kindleアプリで1ページずつ進めながらスクリーンショットを撮影するツール

使用方法:
1. pip install pyautogui pillow
2. Kindleアプリを開いて、撮影したい本の最初のページを表示
3. python kindle_screenshot.py を実行
4. 5秒以内にKindleアプリをアクティブにする
"""

import pyautogui
import time
import os
import sys
from datetime import datetime
from pathlib import Path

# 設定
class Config:
    # 撮影するページ数
    PAGE_COUNT = 10

    # ページめくり後の待機時間（秒）
    # Kindleのアニメーション完了を待つ
    PAGE_TURN_DELAY = 0.5

    # スクリーンショット後の待機時間（秒）
    SCREENSHOT_DELAY = 0.3

    # 保存先ディレクトリ
    OUTPUT_DIR = "kindle_screenshots"

    # ファイル名のプレフィックス
    FILE_PREFIX = "page"

    # 開始前の待機時間（秒）
    # この間にKindleアプリをアクティブにする
    START_DELAY = 5

    # ページめくりのキー（right: 右矢印, left: 左矢印, space: スペース）
    PAGE_TURN_KEY = "right"

    # スクリーンショットの領域（None=全画面, (x, y, width, height)=指定領域）
    SCREENSHOT_REGION = None


def create_output_directory(output_dir: str) -> Path:
    """出力ディレクトリを作成"""
    # タイムスタンプ付きのサブディレクトリを作成
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_path = Path(output_dir) / timestamp
    output_path.mkdir(parents=True, exist_ok=True)
    return output_path


def take_screenshot(output_path: Path, page_number: int, config: Config) -> str:
    """スクリーンショットを撮影して保存"""
    filename = f"{config.FILE_PREFIX}_{page_number:04d}.png"
    filepath = output_path / filename

    if config.SCREENSHOT_REGION:
        screenshot = pyautogui.screenshot(region=config.SCREENSHOT_REGION)
    else:
        screenshot = pyautogui.screenshot()

    screenshot.save(str(filepath))
    return str(filepath)


def turn_page(config: Config):
    """ページをめくる"""
    pyautogui.press(config.PAGE_TURN_KEY)


def run_capture(config: Config):
    """メインのキャプチャ処理"""
    print("=" * 50)
    print("Kindle Screenshot Tool")
    print("=" * 50)
    print(f"\n設定:")
    print(f"  - 撮影ページ数: {config.PAGE_COUNT}")
    print(f"  - ページめくり待機: {config.PAGE_TURN_DELAY}秒")
    print(f"  - 保存先: {config.OUTPUT_DIR}/")
    print(f"  - ページめくりキー: {config.PAGE_TURN_KEY}")
    print()

    # 出力ディレクトリ作成
    output_path = create_output_directory(config.OUTPUT_DIR)
    print(f"保存先フォルダ: {output_path}")
    print()

    # 開始前カウントダウン
    print(f"⚠️  {config.START_DELAY}秒以内にKindleアプリをアクティブにしてください！")
    for i in range(config.START_DELAY, 0, -1):
        print(f"  開始まで {i} 秒...")
        time.sleep(1)
    print()
    print("📸 撮影開始！")
    print()

    # 撮影ループ
    for page in range(1, config.PAGE_COUNT + 1):
        # スクリーンショット撮影
        filepath = take_screenshot(output_path, page, config)
        print(f"  [{page}/{config.PAGE_COUNT}] 保存: {filepath}")

        time.sleep(config.SCREENSHOT_DELAY)

        # 最後のページでなければページめくり
        if page < config.PAGE_COUNT:
            turn_page(config)
            time.sleep(config.PAGE_TURN_DELAY)

    print()
    print("=" * 50)
    print(f"✅ 完了！ {config.PAGE_COUNT}ページを保存しました")
    print(f"📁 保存先: {output_path}")
    print("=" * 50)


def parse_args():
    """コマンドライン引数をパース"""
    import argparse

    parser = argparse.ArgumentParser(
        description="Kindleアプリのスクリーンショットを自動撮影",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
使用例:
  python kindle_screenshot.py                    # デフォルト設定で10ページ撮影
  python kindle_screenshot.py -n 50              # 50ページ撮影
  python kindle_screenshot.py -n 100 -d 1.0      # 100ページを1秒間隔で撮影
  python kindle_screenshot.py -o my_book -n 200  # my_bookフォルダに200ページ保存
  python kindle_screenshot.py --key left         # 左矢印キーでページめくり（逆順）
        """
    )

    parser.add_argument(
        "-n", "--pages",
        type=int,
        default=Config.PAGE_COUNT,
        help=f"撮影するページ数 (デフォルト: {Config.PAGE_COUNT})"
    )

    parser.add_argument(
        "-d", "--delay",
        type=float,
        default=Config.PAGE_TURN_DELAY,
        help=f"ページめくり後の待機秒数 (デフォルト: {Config.PAGE_TURN_DELAY})"
    )

    parser.add_argument(
        "-o", "--output",
        type=str,
        default=Config.OUTPUT_DIR,
        help=f"保存先ディレクトリ (デフォルト: {Config.OUTPUT_DIR})"
    )

    parser.add_argument(
        "-p", "--prefix",
        type=str,
        default=Config.FILE_PREFIX,
        help=f"ファイル名プレフィックス (デフォルト: {Config.FILE_PREFIX})"
    )

    parser.add_argument(
        "-s", "--start-delay",
        type=int,
        default=Config.START_DELAY,
        help=f"開始前の待機秒数 (デフォルト: {Config.START_DELAY})"
    )

    parser.add_argument(
        "-k", "--key",
        type=str,
        choices=["right", "left", "space", "pagedown", "pageup"],
        default=Config.PAGE_TURN_KEY,
        help=f"ページめくりキー (デフォルト: {Config.PAGE_TURN_KEY})"
    )

    parser.add_argument(
        "-r", "--region",
        type=str,
        default=None,
        help="スクリーンショット領域 (x,y,width,height 形式、例: 100,100,800,600)"
    )

    return parser.parse_args()


def main():
    """メイン関数"""
    args = parse_args()

    # 設定を更新
    config = Config()
    config.PAGE_COUNT = args.pages
    config.PAGE_TURN_DELAY = args.delay
    config.OUTPUT_DIR = args.output
    config.FILE_PREFIX = args.prefix
    config.START_DELAY = args.start_delay
    config.PAGE_TURN_KEY = args.key

    if args.region:
        try:
            region = tuple(map(int, args.region.split(",")))
            if len(region) == 4:
                config.SCREENSHOT_REGION = region
            else:
                print("エラー: --region は x,y,width,height の形式で指定してください")
                sys.exit(1)
        except ValueError:
            print("エラー: --region の値が不正です")
            sys.exit(1)

    try:
        run_capture(config)
    except KeyboardInterrupt:
        print("\n\n⚠️ 中断されました")
        sys.exit(0)


if __name__ == "__main__":
    main()
