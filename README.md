# Slack API メッセージ送信スクリプト

このスクリプトは、Slack APIを使用して指定のチャンネルにメッセージを投稿するPythonスクリプトです。

## 📋 必要なもの

1. **Slackワークスペース** - メッセージを送信したいSlackワークスペース
2. **Python 3.7以上** - スクリプトを実行するためのPython
3. **インターネット接続** - Slack APIにアクセスするため

## 🚀 セットアップ手順

### 1. 依存関係のインストール

```bash
pip install -r requirements.txt
```

### 2. Slack Appの作成と設定

#### Step 1: Slack Appを作成
1. [Slack API](https://api.slack.com/apps) にアクセス
2. 「Create New App」をクリック
3. 「From scratch」を選択
4. App名を入力（例：「メッセージ送信Bot」）
5. ワークスペースを選択して「Create App」をクリック

#### Step 2: Bot Token Scopesを設定
1. 左メニューから「OAuth & Permissions」をクリック
2. 「Scopes」セクションの「Bot Token Scopes」で以下を追加：
   - `chat:write` - メッセージを送信する権限
   - `channels:read` - チャンネル情報を読み取る権限（オプション）

#### Step 3: Appをワークスペースにインストール
1. 「OAuth & Permissions」ページの上部で「Install to Workspace」をクリック
2. 権限を確認して「Allow」をクリック

#### Step 4: Bot Tokenを取得
1. インストール後、「Bot User OAuth Token」が表示されます
2. このトークン（`xoxb-`で始まる）をコピー

### 3. チャンネルIDの取得

#### 方法1: Slack Webで確認
1. 投稿したいチャンネルを開く
2. ブラウザのURLを確認
3. `https://app.slack.com/client/T0123456789/C0123456789` の形式で、最後の部分がチャンネルID

#### 方法2: チャンネル名から取得
1. チャンネル名の前に`#`を付けて右クリック
2. 「リンクをコピー」を選択
3. コピーしたリンクの最後の部分がチャンネルID

### 4. 設定ファイルの編集

`config.env`ファイルを編集して、取得した情報を設定：

```env
# Slack API設定
SLACK_BOT_TOKEN=xoxb-your-actual-bot-token-here
SLACK_CHANNEL_ID=C0123456789

# メッセージ設定
DEFAULT_MESSAGE=こんにちは！Slack APIからの投稿です。
```

## 🎯 使用方法

### 基本的な使用方法

```bash
python slack_message_sender.py
```

### カスタムメッセージを送信する場合

`config.env`ファイルの`DEFAULT_MESSAGE`を変更するか、スクリプトを編集してメッセージを変更できます。

## 🔧 トラブルシューティング

### よくあるエラーと解決方法

#### 1. 「invalid_auth」エラー
- **原因**: Bot Tokenが間違っている
- **解決方法**: `config.env`の`SLACK_BOT_TOKEN`を正しいトークンに更新

#### 2. 「channel_not_found」エラー
- **原因**: チャンネルIDが間違っている、またはBotがチャンネルに参加していない
- **解決方法**: 
  - チャンネルIDを確認
  - Botをチャンネルに招待（`/invite @Bot名`）

#### 3. 「missing_scope」エラー
- **原因**: Botに必要な権限が不足している
- **解決方法**: Slack Appの設定で`chat:write`スコープを追加

#### 4. 「not_in_channel」エラー
- **原因**: Botがチャンネルに参加していない
- **解決方法**: チャンネルで`/invite @Bot名`を実行

## 📁 ファイル構成

```
slack/
├── slack_message_sender.py  # メインスクリプト
├── config.env              # 環境設定ファイル
├── requirements.txt        # Python依存関係
└── README.md              # このファイル
```

## 🔒 セキュリティ注意事項

- Bot Tokenは機密情報です。GitHubなどに公開しないでください
- `config.env`ファイルは`.gitignore`に追加することを推奨します
- 本番環境では、環境変数として設定することを推奨します

## 📞 サポート

問題が発生した場合は、以下を確認してください：
1. すべての設定が正しく行われているか
2. Botがチャンネルに参加しているか
3. インターネット接続が正常か

## 🎉 成功時の確認

スクリプトが正常に実行されると、以下のような出力が表示されます：

```
🚀 Slack メッセージ送信スクリプトを開始します...
==================================================
📤 チャンネル C0123456789 にメッセージを送信中...
✅ メッセージが正常に送信されました！
📝 送信したメッセージ: こんにちは！Slack APIからの投稿です。
📅 送信時刻: 1234567890.123456
🎉 スクリプトが正常に完了しました！
```
