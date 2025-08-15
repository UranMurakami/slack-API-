#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Slack API を使用した高度なメッセージ送信スクリプト
ファイル添付、スレッド返信、絵文字対応など
"""

import os
import sys
from dotenv import load_dotenv
from slack_sdk import WebClient
from slack_sdk.errors import SlackApiError
from datetime import datetime

def load_environment():
    """環境変数を読み込む"""
    load_dotenv('config.env')
    
    bot_token = os.getenv('SLACK_BOT_TOKEN')
    channel_id = os.getenv('SLACK_CHANNEL_ID')
    default_message = os.getenv('DEFAULT_MESSAGE', 'こんにちは！Slack APIからの投稿です。')
    
    return bot_token, channel_id, default_message

def create_slack_client(bot_token):
    """Slackクライアントを作成"""
    if not bot_token or bot_token == 'xoxb-your-bot-token-here':
        print("❌ エラー: SLACK_BOT_TOKENが設定されていません。")
        return None
    
    return WebClient(token=bot_token)

def send_simple_message(client, channel_id, message):
    """シンプルなメッセージを送信"""
    try:
        response = client.chat_postMessage(
            channel=channel_id,
            text=message
        )
        
        if response["ok"]:
            print("✅ メッセージが正常に送信されました！")
            print(f"📝 送信したメッセージ: {message}")
            return response['ts']
        else:
            print("❌ メッセージの送信に失敗しました。")
            return None
            
    except SlackApiError as e:
        print(f"❌ Slack API エラー: {e.response['error']}")
        return None

def send_formatted_message(client, channel_id, message, emoji="🚀"):
    """フォーマットされたメッセージを送信"""
    try:
        formatted_message = f"{emoji} {message}"
        response = client.chat_postMessage(
            channel=channel_id,
            text=formatted_message
        )
        
        if response["ok"]:
            print("✅ フォーマットされたメッセージが送信されました！")
            return response['ts']
        else:
            print("❌ メッセージの送信に失敗しました。")
            return None
            
    except SlackApiError as e:
        print(f"❌ Slack API エラー: {e.response['error']}")
        return None

def send_thread_reply(client, channel_id, thread_ts, message):
    """スレッドに返信"""
    try:
        response = client.chat_postMessage(
            channel=channel_id,
            thread_ts=thread_ts,
            text=message
        )
        
        if response["ok"]:
            print("✅ スレッド返信が送信されました！")
            return True
        else:
            print("❌ スレッド返信の送信に失敗しました。")
            return False
            
    except SlackApiError as e:
        print(f"❌ Slack API エラー: {e.response['error']}")
        return False

def send_file_message(client, channel_id, file_path, message="ファイルを添付しました"):
    """ファイルを添付してメッセージを送信"""
    try:
        if not os.path.exists(file_path):
            print(f"❌ ファイルが見つかりません: {file_path}")
            return None
        
        # ファイルをアップロード
        with open(file_path, 'rb') as file:
            response = client.files_upload_v2(
                channel=channel_id,
                file=file,
                title=os.path.basename(file_path),
                initial_comment=message
            )
        
        if response["ok"]:
            print("✅ ファイル付きメッセージが送信されました！")
            print(f"📎 添付ファイル: {file_path}")
            return response['ts']
        else:
            print("❌ ファイルの送信に失敗しました。")
            return None
            
    except SlackApiError as e:
        print(f"❌ Slack API エラー: {e.response['error']}")
        return None
    except Exception as e:
        print(f"❌ ファイル送信エラー: {str(e)}")
        return None

def send_scheduled_message(client, channel_id, message, post_at):
    """スケジュールされたメッセージを送信"""
    try:
        response = client.chat_scheduleMessage(
            channel=channel_id,
            text=message,
            post_at=post_at
        )
        
        if response["ok"]:
            print("✅ スケジュールされたメッセージが設定されました！")
            print(f"📅 送信予定時刻: {datetime.fromtimestamp(post_at)}")
            return response['scheduled_message_id']
        else:
            print("❌ スケジュールメッセージの設定に失敗しました。")
            return None
            
    except SlackApiError as e:
        print(f"❌ Slack API エラー: {e.response['error']}")
        return None

def get_channel_info(client, channel_id):
    """チャンネル情報を取得"""
    try:
        response = client.conversations_info(channel=channel_id)
        
        if response["ok"]:
            channel = response["channel"]
            print(f"📊 チャンネル情報:")
            print(f"   名前: #{channel['name']}")
            print(f"   ID: {channel['id']}")
            print(f"   メンバー数: {channel.get('num_members', 'N/A')}")
            return channel
        else:
            print("❌ チャンネル情報の取得に失敗しました。")
            return None
            
    except SlackApiError as e:
        print(f"❌ Slack API エラー: {e.response['error']}")
        return None

def main():
    """メイン関数"""
    print("🚀 高度なSlack メッセージ送信スクリプトを開始します...")
    print("=" * 60)
    
    # 環境変数を読み込み
    bot_token, channel_id, default_message = load_environment()
    
    if not channel_id or channel_id == 'C0123456789':
        print("❌ エラー: SLACK_CHANNEL_IDが設定されていません。")
        return
    
    # Slackクライアントを作成
    client = create_slack_client(bot_token)
    if not client:
        return
    
    # チャンネル情報を取得
    print("📊 チャンネル情報を取得中...")
    get_channel_info(client, channel_id)
    print()
    
    # 1. シンプルなメッセージを送信
    print("1️⃣ シンプルなメッセージを送信...")
    thread_ts = send_simple_message(client, channel_id, default_message)
    print()
    
    if thread_ts:
        # 2. スレッドに返信
        print("2️⃣ スレッドに返信...")
        send_thread_reply(client, channel_id, thread_ts, "これはスレッド返信です！")
        print()
        
        # 3. フォーマットされたメッセージを送信
        print("3️⃣ フォーマットされたメッセージを送信...")
        send_formatted_message(client, channel_id, "絵文字付きのメッセージです！", "🎉")
        print()
        
        # 4. スケジュールされたメッセージを設定（5分後）
        print("4️⃣ スケジュールされたメッセージを設定...")
        post_at = int(datetime.now().timestamp()) + 300  # 5分後
        send_scheduled_message(client, channel_id, "これは5分後に送信されるメッセージです！", post_at)
        print()
    
    print("🎉 すべての操作が完了しました！")

if __name__ == "__main__":
    main()
