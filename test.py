import requests
import json

# APIのエンドポイントURL (main.pyを起動した際のアドレス)
API_URL = "http://127.0.0.1:8000/search"

def run_search_test(query: str, top_k: int = 5):
    """
    指定されたクエリで論文検索APIをテストし、結果を表示する関数
    
    Args:
        query (str): 検索したいテキスト
        top_k (int): 上位何件の結果を取得するか
    """
    print("=" * 70)
    print(f"【テスト実行】クエリ: '{query}', 取得件数: {top_k}")
    print("=" * 70)

    # APIに送信するリクエストボディ
    payload = {
        "query": query,
        "top_k": top_k
    }

    try:
        # POSTリクエストを送信 (タイムアウトを30秒に設定)
        response = requests.post(API_URL, json=payload, timeout=30)
        
        # エラーがあれば例外を発生させる (例: 404 Not Found, 500 Internal Server Error)
        response.raise_for_status()

        # レスポンスをJSONとして解析
        data = response.json()

        print(f"--- 検索結果: {len(data.get('results', []))} 件 ---")
        
        results = data.get('results')
        if not results:
            print("関連する論文は見つかりませんでした。")
            return

        # ✨要件: 検索結果を一覧表示
        for i, result in enumerate(results):
            print(f"\n--- 候補 {i + 1} ---")
            print(f"  ▶︎ タイトル: {result.get('title', 'N/A')}")
            # ✨要件: 関連性のスコア表示
            print(f"  ▶︎ 関連スコア: {result.get('score', -1.0):.4f} (値が小さいほどクエリに類似)")
            print(f"  ▶︎ ファイル名: {result.get('filename', 'N/A')}")
            print(f"  ▶︎ ベストチャンク (クエリに最も関連する部分):")
            print(f"    「...{result.get('best_chunk', 'N/A')}...」")
            
    except requests.exceptions.RequestException as e:
        print(f"\n❌ APIへの接続エラー ❌")
        print(f"エラー内容: {e}")
        print("\n[確認してください]")
        print("1. FastAPIサーバー (main.py) が起動していますか？")
        print("   (起動コマンド例: uvicorn main:app --reload)")
        print("2. APIのURLは正しいですか？ (現在の手元の設定: " + API_URL + ")")
        
    except json.JSONDecodeError:
        print("\n❌ レスポンスの解析エラー ❌")
        print("APIからの応答が正しいJSON形式ではありません。サーバー側のログを確認してください。")

    except Exception as e:
        print(f"\n❌ 予期せぬエラーが発生しました ❌")
        print(f"エラー内容: {e}")

if __name__ == "__main__":
    print("論文検索APIのテストを開始します...\n")
    
     # --- ここにテストしたい検索クエリを記述してください ---
    
    # # ✅ テストケース1: 一般的な技術用語で検索
    # run_search_test(query="deep learning model optimization")

    # # ✅ テストケース2: 具体的な論文タイトルで検索
    # run_search_test(query="Attention Is All You Need")

    # # ✅ テストケース3: 取得件数 (top_k) を3件に変更してテスト
    # run_search_test(query="transformer architecture", top_k=3)

    # ✅ テストケース4: 日本語のクエリで検索
    run_search_test(query="動画視聴")

    print("\n" + "=" * 70)
    print("すべてのテストケースが完了しました。")