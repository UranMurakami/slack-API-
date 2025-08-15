#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Slack Botの接続とチャンネル参加状況をテストするスクリプト
"""

import os
from dotenv import load_dotenv
from slack_sdk import WebClient
from slack_sdk.errors import SlackApiError

def test_connection():
    """Botの接続とチャンネル参加状況をテスト"""
    print("🔍 Slack Bot接続テストを開始します...")
    print("=" * 50)
    
    # 環境変数を読み込み
    load_dotenv('config.env')
    bot_token = os.getenv('SLACK_BOT_TOKEN')
    channel_id = os.getenv('SLACK_CHANNEL_ID')
    
    if not bot_token or not channel_id:
        print("❌ 環境変数が正しく設定されていません")
        return
    
    # Slackクライアントを作成
    client = WebClient(token=bot_token)
    
    try:
        # 1. Botの認証テスト
        print("1️⃣ Bot認証テスト...")
        auth_test = client.auth_test()
        if auth_test["ok"]:
            print(f"✅ Bot認証成功: {auth_test['user']}")
            print(f"   ワークスペース: {auth_test['team']}")
        else:
            print("❌ Bot認証失敗")
            return
        
        # 2. チャンネル情報の取得
        print("\n2️⃣ チャンネル情報取得...")
        try:
            channel_info = client.conversations_info(channel=channel_id)
            if channel_info["ok"]:
                channel = channel_info["channel"]
                print(f"✅ チャンネル情報取得成功:")
                print(f"   名前: #{channel['name']}")
                print(f"   ID: {channel['id']}")
                print(f"   プライベート: {channel.get('is_private', False)}")
            else:
                print("❌ チャンネル情報取得失敗")
                return
        except SlackApiError as e:
            print(f"❌ チャンネル情報取得エラー: {e.response['error']}")
            return
        
        # 3. Botがチャンネルに参加しているかテスト
        print("\n3️⃣ チャンネル参加状況テスト...")
        try:
            # メッセージ送信を試行
            response = client.chat_postMessage(
                channel=channel_id,
                text="🤖 これは接続テストメッセージです。"
            )
            
            if response["ok"]:
                print("✅ Botがチャンネルに正常に参加しています！")
                print("✅ メッセージ送信テスト成功")
                
                # テストメッセージを削除
                try:
                    client.chat_delete(
                        channel=channel_id,
                        ts=response['ts']
                    )
                    print("✅ テストメッセージを削除しました")
                except:
                    print("⚠️ テストメッセージの削除に失敗しました（手動で削除してください）")
                    
            else:
                print("❌ メッセージ送信に失敗しました")
                
        except SlackApiError as e:
            error = e.response['error']
            print(f"❌ メッセージ送信エラー: {error}")
            
            if error == "not_in_channel":
                print("\n🔧 解決方法:")
                print("1. Slackでチャンネルを開く")
                print("2. チャンネルで以下のコマンドを入力:")
                print(f"   /invite @{auth_test['user']}")
                print("3. または、チャンネル設定からBotを追加")
            elif error == "missing_scope":
                print("\n🔧 解決方法:")
                print("Slack Appの設定で 'chat:write' スコープを追加してください")
            elif error == "channel_not_found":
                print("\n🔧 解決方法:")
                print("チャンネルIDが正しいか確認してください")
        
        print("\n🎉 テスト完了！")
        
    except SlackApiError as e:
        print(f"❌ Slack API エラー: {e.response['error']}")
    except Exception as e:
        print(f"❌ 予期しないエラー: {str(e)}")

if __name__ == "__main__":
    test_connection()
