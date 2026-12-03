# アフィリエイトスロット一覧（BJトレーナー / bj.shoubu-lab.com）

> **制約**: このドメインはギャンブル隔離ドメイン。掲載できるのは**書籍・学習コンテンツのみ**。
> オンラインカジノ・賭博サービスへのリンクは絶対に設置しない。

## スロット（index.html #books セクション内、`data-aff` 属性で特定）

| スロットID | 商品 | リンク先 | 状態 |
|---|---|---|---|
| RAKUTEN_BJ_BOOK1 | カードカウンティング入門（パンローリング） | 楽天ブックス item 11481539 | 楽天アフィリ実リンク済 |
| RAKUTEN_BJ_BOOK2 | 実践カードカウンティングでカジノに勝つ方法 | 楽天ブックス item 16519705 | 楽天アフィリ実リンク済 |
| RAKUTEN_BJ_BOOK3 | 賭けの考え方（パンローリング） | 楽天ブックス item 11325982 | 楽天アフィリ実リンク済 |
| RAKUTEN_BJ_CC_A／_A_IMG | 実践カードカウンティング（/articles/card-counting-limits 冒頭の本カード・J1166） | 楽天ブックス item 16519705 | 楽天アフィリ実リンク済（2026-12-02） |
| RAKUTEN_BJ_BASIC_A／_A_IMG | カードカウンティング入門（/articles/basic-strategy・J1166） | 楽天ブックス item 11481539 | 同上 |
| RAKUTEN_BJ_INS_A／_A_IMG | 賭けの考え方（/articles/insurance-bet・J1166） | 楽天ブックス item 11325982 | 同上 |
| RAKUTEN_BJ_DOUBLE_A／_A_IMG | カードカウンティング入門（/articles/double-down・WP-4 cta-card） | 楽天ブックス item 11481539 | 同上（2026-12-04） |
| RAKUTEN_BJ_SPLIT_A／_A_IMG | カードカウンティング入門（/articles/split-strategy） | 同上 | 同上 |
| RAKUTEN_BJ_S17_A／_A_IMG | カードカウンティング入門（/articles/s17-vs-h17） | 同上 | 同上 |
| RAKUTEN_BJ_STRATDECKS_A／_A_IMG | カードカウンティング入門（/articles/strategy-by-decks） | 同上 | 同上 |
| RAKUTEN_BJ_DECKS_A／_A_IMG | カードカウンティング入門（/articles/number-of-decks） | 同上 | 同上 |
| RAKUTEN_BJ_SURR_A／_A_IMG | 賭けの考え方（/articles/surrender） | 楽天ブックス item 11325982 | 同上 |
| NOTE_CTA | note攻略記事への導線 | `<div id="note-cta" hidden>`（`<!-- note導線プレースホルダ -->` 直下） | 未使用（位置のみ確保） |

## 運用メモ

- リンク差し替え時は `data-aff="スロットID"` でgrepして該当 `<a>` の href のみ更新
- 全リンクに `target="_blank" rel="nofollow sponsored noopener"` を維持
- セクション冒頭の「広告・PR」バッジと末尾の楽天アフィリ開示文は削除しない
- push で自動デプロイ（リポジトリ直下の index.html がそのまま公開物）

---

## 🔴 楽天リンクを追加するときは必ず「計測ID」を入れる（2026-09-03 制定）

このサイトの計測ID＝**`_RTLink143605`（bj）**。

形式（アフィリID の直後にパスセグメントとして入れる）：

```
https://hb.afl.rakuten.co.jp/ichiba/{アフィリID}/_RTLink143605?pc={URLエンコードした商品URL}&link_type=text
```

- `/hgc/` 形式でも同じ位置に入れれば有効（302 で `/ichiba/` へ引き継がれる。2026-09-03 実測）
- **これが無いと楽天のサイト別レポートに載らず、どのサイトの成果か永久に分からなくなる**
- 全サイトのID対応表と発行手順＝`~/Desktop/claude/affiliate_links.md` の「楽天 計測ID（site_pointback_id）」節

## 🔴 utm を付けてよい条件（2026-09-13・正本＝`~/Desktop/claude/memory/analytics_snapshot.md` §2-B）

判定軸は「リンクをどこに置いたか」ではなく **「着地先が自分のGA4プロパティかどうか」**。

- ✅ 付ける＝**外部の面へ送る**リンク（note/Amazon/Gumroad…）／**外部から自社サイトへ**送るリンク／**別ドメインの自社サイト**へ送るリンク
- ❌ 付けない＝**同じGA4プロパティ内の内部リンク**／**リダイレクトの着地先**（`/短縮 → /実体?utm_...`）
- 理由＝GA4 はセッションの帰属を `session_start` が運ぶ utm で決め、**本当の参照元を上書きする**。
  「不要なリファラー」設定は `ignore_referrer` を付けるだけで **utm には効かない＝後から救えない**
- 検査＝`grep -rn "utm_" --include="_redirects" .` が **0行** ／ `curl -sI <短縮URL>` の `location` に `utm_` が無い
- 実害＝2026-09-07、宅建GYMの最多クリック面 `/note`（自然検索 5クリック/41表示）が着地で utm を着せ、
  **自然検索の流入がGA4上で「note経由」に化けていた**（2026-09-13 時点で**未修正**）

## 点検ログ（週次・SHIP-03）

> 書式＝`YYYY-MM-DD｜実数 n／表 n｜差分`。**書かない週＝SHIP-03 が止まった週**として人事が数える。

- 2026-09-16｜実数 3／表 4（うち NOTE_CTA は位置のみ確保・未使用）｜差分なし
- 2026-09-20｜実数 3／表 4（うち NOTE_CTA は位置のみ確保・未使用）｜差分なし
- 2026-09-23｜実数 3／表 4（うち NOTE_CTA は位置のみ確保・未使用）｜差分なし
- 2026-09-30｜実数 3／表 4（うち NOTE_CTA は位置のみ確保・未使用）｜差分なし
- 2026-10-08｜実数 3／表 4（うち NOTE_CTA は位置のみ確保・未使用）｜差分なし

- 2026-10-15｜実数 3／表 4(NOTE_CTAは位置のみ)｜差分なし（前週と同一）
- 2026-10-28｜実数 3／表 4(NOTE_CTAは位置のみ)｜差分なし（前週と同一）
