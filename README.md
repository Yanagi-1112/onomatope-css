# うごきのオノマトペばこ — onomatope.css

日本語オノマトペ → CSSアニメーション翻訳辞典。**class を付けるだけ**、または **AIにたのむだけ**で、UIにかわいくて気持ちいいモーションが付きます。

🧸 **デモ:** https://yanagi-1112.github.io/onomatope-css/

![うごきのオノマトペばこ — ローディングのモーション](docs/demo-hero.gif)

シーン別に29種:

| シーン | オノマトペ |
|---|---|
| まってもらう（ローディング） | ぴょんぴょん ・ くるくる ・ たぷたぷ ・ すーはー ・ しゅるしゅる ・ ちらちら ・ ぐるぐる ・ もくもく |
| できた！（成功・完了） | ぱっ ・ ぽんっ ・ すとんっ ・ きらきら |
| おっと（エラー・注意） | ぷるぷる ・ ぶるぶる ・ どきっ |
| こっちみて（通知・誘導） | ぴょこっ ・ ゆらゆら ・ ちょんちょん ・ ふわっ |
| あらわれる・きえる（出現・退場） | ふわっイン ・ しゅっ ・ ぽよんっ ・ すーっ |
| ながしっぱなし（背景・動画素材） | なみなみ ・ ふわふわ ・ すいすい ・ ころころ ・ ゆらめき ・ きらきら星空 |

| できた！（タップで再生） | おっと（エラー・注意） |
|---|---|
| ![成功・完了のモーション](docs/demo-dekita.gif) | ![エラー・注意のモーション](docs/demo-otto.gif) |

## 使い方① AIにたのむ（いちばん簡単）

あなたのAIアシスタント（Claude、ChatGPT、Copilot など）にこう貼るだけ:

> https://yanagi-1112.github.io/onomatope-css/llms.txt を読んで、「ぷるぷる (puru-puru)」のうごきをこの入力欄のエラー表示に適用して。

[llms.txt](https://yanagi-1112.github.io/onomatope-css/llms.txt) に全モーションの意味・使い所・完全なCSSが載っているので、AIが1回読むだけで正確に実装できます。デモページの各カードの「AIにたのむ」ボタンでこの指示文をコピーできます。

## 使い方② 自分で貼る

CSSを読み込んで class を付けるだけ:

```html
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/Yanagi-1112/onomatope-css/onomatope.css">

<button class="puru-puru">ぷるぷるするボタン</button>
<div class="pyon-pyon"><i></i><i></i><i></i></div> <!-- 3ドットローダー -->
```

または、デモページの「CSSコピー」ボタンで必要なモーションのスニペットだけコピーして、自分のCSSに貼ってください（依存なしで動きます）。

### 速さの調整

```html
<div class="poyon" style="--op-duration:.4s">はやめにぽよんっ</div>
```

### 1回再生系（エラー・成功・出現）の再生

イベント発生時に class を付けます:

```js
input.classList.add('puru-puru');
input.addEventListener('animationend', () => input.classList.remove('puru-puru'), { once: true });
```

## 背景・動画素材として

デモページの「ながしっぱなし」カテゴリは **「ぜんがめん」ボタンで全画面ループ**になります。マウスを止めるとUIが消えるので、そのまま画面録画すれば配信の待機画面や動画の背景素材として使えます。

![全画面モードのきらきら星空ループ](docs/demo-zengamen.gif)

## しくみ

- 全モーション transform / opacity ベース（GPUフレンドリー、レイアウト崩し無し）
- keyframes は `op-` プレフィックスで衝突回避
- `prefers-reduced-motion: reduce` 対応済み
- 依存ゼロ、1ファイル

## あなたのオノマトペ、募集中

「この動き、日本語だとこのオノマトペでは？」「『ざわざわ』が欲しい」など、Issue / PR 大歓迎です。1オノマトペ = 1クラス + 1keyframes、transform/opacityベース、というルールだけ守ってください。

X では [#うごきのおもちゃばこ](https://x.com/hashtag/うごきのおもちゃばこ) で作例を共有してください。

## License

MIT — クレジット不要・商用可・改変可。ご自由にどうぞ。

---

*このライブラリは [@gosrum さんのポスト](https://x.com/gosrum/status/2076133365456232867)の「うごきのおもちゃばこ」に着想を得て、Claude (Fable 5) と一緒に作りました。*
