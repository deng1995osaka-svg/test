"""
試験監督バイト職位取得ツール（Streamlit Web版）

本アプリケーションは SerpApi Google Jobs API を使用して
「試験監督 バイト」（東京）の職位を取得し、Web インターフェースで結果を表示します。
"""

from __future__ import annotations

import os

import pandas as pd
import streamlit as st

from utils import fetch_jobs, normalize_jobs

# API Key を設定（環境変数 SERPAPI_KEY があれば使用、なければデフォルト値を使用）
SERPAPI_KEY = os.getenv("SERPAPI_KEY", "d2d201718b4e7854f8a54ca358aa6a2e4f9ee82ab9104f6460942bcddc12426f")


def main():
    """Streamlit アプリケーションのメイン関数"""
    # ページ設定
    st.set_page_config(
        page_title="試験監督バイト職位取得ツール",
        page_icon="📋",
        layout="wide",
    )

    # タイトルと説明
    st.title("📋 試験監督バイト職位取得ツール")
    st.markdown("---")
    st.markdown(
        """
        本ツールは SerpApi を使用して **"試験監督 バイト"**（東京エリア）の最新職位情報を自動取得します。
        
        **使用方法：**
        1. 「取得開始」ボタンをクリック
        2. データ読み込み完了後、職位リストを確認
        """
    )

    # API Key は直接コードに設定済み
    api_key = SERPAPI_KEY

    # 取得ボタン
    st.markdown("---")
    if st.button("🚀 取得開始", type="primary", use_container_width=True):
        try:
            # 元のデータを取得
            with st.spinner("SerpApi からデータを取得中..."):
                raw_jobs = fetch_jobs(api_key)
            st.success(f"✅ {len(raw_jobs)} 件の職位情報を取得しました")

            # データの標準化と重複除去
            cleaned_jobs = normalize_jobs(raw_jobs, default_post_date="データなし")
            st.info(f"ℹ️ 重複除去後、{len(cleaned_jobs)} 件の職位が残りました")

            # データを session_state に保存して、後続の表示に使用
            st.session_state["jobs_data"] = cleaned_jobs
            st.session_state["raw_count"] = len(raw_jobs)

        except Exception as e:
            st.error(f"❌ エラー：{str(e)}")
            st.session_state["jobs_data"] = None

    # データテーブルを表示
    if "jobs_data" in st.session_state and st.session_state["jobs_data"]:
        st.markdown("---")
        st.markdown("### 📊 職位リスト")

        jobs_data = st.session_state["jobs_data"]
        raw_count = st.session_state.get("raw_count", len(jobs_data))

        # 統計情報を表示
        col1, col2 = st.columns(2)
        with col1:
            st.metric("元データ", raw_count)
        with col2:
            st.metric("重複除去後", len(jobs_data))

        # DataFrame を作成
        df = pd.DataFrame(jobs_data)

        # URL 列をクリック可能なリンクに変換
        if "url" in df.columns:
            df["リンク"] = df["url"].apply(
                lambda x: f'<a href="{x}" target="_blank">🔗 職位を確認</a>'
            )
            # 列の順序を再配置
            df_display = df[["title", "post_date", "リンク"]].copy()
            df_display.columns = ["職位タイトル", "投稿日時", "操作"]
        else:
            df_display = df.copy()

        # テーブルを表示（HTML を使用してリンクをレンダリング）
        st.markdown(df_display.to_html(escape=False, index=False), unsafe_allow_html=True)

        # ダウンロードボタン（CSV ダウンロードを提供）
        st.markdown("---")
        csv = df[["title", "post_date", "url"]].to_csv(index=False, encoding="utf-8-sig")
        st.download_button(
            label="📥 CSV ファイルとしてダウンロード",
            data=csv,
            file_name=f"jobs_{pd.Timestamp.now().strftime('%Y%m%d_%H%M%S')}.csv",
            mime="text/csv",
        )


if __name__ == "__main__":
    main()

