#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Slack API を使用してチャンネルにメッセージを投稿するスクリプト
初心者向けの簡単な使用方法
"""

import os
import sys
from dotenv import load_dotenv
from slack_sdk import WebClient
from slack_sdk.errors import SlackApiError

def load_environment():
    """環境変数を読み込む"""
    # config.envファイルから環境変数を読み込み
    load_dotenv('config.env')
    
    # 必要な環境変数を取得
    bot_token = os.getenv('SLACK_BOT_TOKEN')
    channel_id = os.getenv('SLACK_CHANNEL_ID')
    default_message = os.getenv('DEFAULT_MESSAGE', 'こんにちは！Slack APIからの投稿です。')
    
    return bot_token, channel_id, default_message

def create_slack_client(bot_token):
    """Slackクライアントを作成"""
    if not bot_token or bot_token == 'xoxb-your-bot-token-here':
        print("❌ エラー: SLACK_BOT_TOKENが設定されていません。")
        print("config.envファイルでSLACK_BOT_TOKENを設定してください。")
        return None
    
    return WebClient(token=bot_token)

def send_message(client, channel_id, message):
    """メッセージを送信"""
    try:
        # Slack APIを使用してメッセージを投稿
        response = client.chat_postMessage(
            channel=channel_id,
            text=message
        )
        
        if response["ok"]:
            print("✅ メッセージが正常に送信されました！")
            print(f"📝 送信したメッセージ: {message}")
            print(f"📅 送信時刻: {response['ts']}")
            return True
        else:
            print("❌ メッセージの送信に失敗しました。")
            return False
            
    except SlackApiError as e:
        print(f"❌ Slack API エラー: {e.response['error']}")
        return False
    except Exception as e:
        print(f"❌ 予期しないエラーが発生しました: {str(e)}")
        return False

def main():
    """メイン関数"""
    print("🚀 Slack メッセージ送信スクリプトを開始します...")
    print("=" * 50)
    
    # 環境変数を読み込み
    bot_token, channel_id, default_message = load_environment()
    
    # チャンネルIDの確認
    if not channel_id or channel_id == 'C0123456789':
        print("❌ エラー: SLACK_CHANNEL_IDが設定されていません。")
        print("config.envファイルでSLACK_CHANNEL_IDを設定してください。")
        return
    
    # Slackクライアントを作成
    client = create_slack_client(bot_token)
    if not client:
        return
    
    # メッセージを送信
    print(f"📤 チャンネル {channel_id} にメッセージを送信中...")
    success = send_message(client, channel_id, default_message)
    
    if success:
        print("🎉 スクリプトが正常に完了しました！")
    else:
        print("💥 スクリプトがエラーで終了しました。")
        sys.exit(1)

if __name__ == "__main__":
    main()
