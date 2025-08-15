#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
環境変数の読み込みをデバッグするスクリプト
"""

import os
from dotenv import load_dotenv

def debug_environment():
    """環境変数の読み込みをデバッグ"""
    print("🔍 環境変数のデバッグを開始します...")
    print("=" * 50)
    
    # 現在のディレクトリを確認
    current_dir = os.getcwd()
    print(f"📁 現在のディレクトリ: {current_dir}")
    
    # config.envファイルの存在確認
    config_file = 'config.env'
    if os.path.exists(config_file):
        print(f"✅ {config_file} ファイルが見つかりました")
        
        # ファイルの内容を読み込み
        with open(config_file, 'r', encoding='utf-8') as f:
            content = f.read()
        print(f"📄 ファイル内容:\n{content}")
    else:
        print(f"❌ {config_file} ファイルが見つかりません")
        return
    
    # 環境変数を読み込み
    print("\n🔄 環境変数を読み込み中...")
    load_dotenv('config.env')
    
    # 環境変数の値を確認
    bot_token = os.getenv('SLACK_BOT_TOKEN')
    channel_id = os.getenv('SLACK_CHANNEL_ID')
    default_message = os.getenv('DEFAULT_MESSAGE')
    
    print(f"🔑 SLACK_BOT_TOKEN: {bot_token}")
    print(f"📺 SLACK_CHANNEL_ID: {channel_id}")
    print(f"💬 DEFAULT_MESSAGE: {default_message}")
    
    # 値の検証
    print("\n🔍 値の検証:")
    if bot_token and bot_token != 'xoxb-your-bot-token-here':
        print("✅ SLACK_BOT_TOKEN: 設定済み")
    else:
        print("❌ SLACK_BOT_TOKEN: 未設定またはデフォルト値")
    
    if channel_id and channel_id != 'C0123456789':
        print("✅ SLACK_CHANNEL_ID: 設定済み")
    else:
        print("❌ SLACK_CHANNEL_ID: 未設定またはデフォルト値")
    
    if default_message:
        print("✅ DEFAULT_MESSAGE: 設定済み")
    else:
        print("❌ DEFAULT_MESSAGE: 未設定")

if __name__ == "__main__":
    debug_environment()
