# Interactive article figures

Native figures and interactive explanations for the English and Chinese 3Card Royale article. Diagram labels, card ranks, captions and chart axes use live text with the article's typography, rather than text embedded in images.

Four interactive explanations:

- Attack/defense counterfactuals with the actual score rules.
- Three recorded positions, linked to their 336-dimensional observation encoding.
- A recorded legal move decoded through the production action grammar and prefix mask.
- Measured win rates, model sizes and complete-decision latency, with an opponent selector.

Twelve native figure types cover the opening, card zones, visual identity, design system, finale, wounds, round flow, system architecture, autoregressive training, data pipeline, Arena workflow and sharing. The design-system figure switches between day and night; the training curve exposes all 40 recorded epochs; sharing has three switchable views. The hand-score table also uses native cards. The cover uses the game’s own wordmark, card fan and bay skyline. The board, match result, replay and exported image come from one recorded match.

Native figures remain readable without JavaScript. The four interactive explanations retain their original image fallbacks without JavaScript; printing uses their live figures when enhanced. All three sharing views are included in print output. The complete measurements table remains in the article. No policy inference or fabricated model scores run in these figures.

Run `python3 _tools/3card-native-figures.py` to regenerate the bilingual HTML partials in `_includes/royale-native/`. Shared faces and suit masks live in `css/royale-cards.css`. Figure layouts live in `css/royale-native.css`; the small interactive layer is `native.js`.

## Visual grammar

Text uses the article type scale while cards and diagrams reflow independently. Sequence uses arrows, alternative outcomes branch, and parallel recipes align in separate lanes. The round diagram includes early termination and hand-refill timing; the architecture shows the actual information boundary. The data pipeline keeps the two separately generated datasets distinct. Methods and provenance belong in captions or the article, rather than inside decorative boxes. The theme comparison also lets readers play the wild card as the ace of hearts.

## Editorial structure

The main reading path starts with the reason to play: one ordinary deck for two, tactical choices within a short game, and a longer race to Ace. Identity and rules support that experience. Strategy experiments then offer an optional deeper look and a way to contribute new opponents.

Keep the result and its limits visible. Put encoding details, training recipes and evaluation methods in `royale-depth` disclosures. Figure links open their containing disclosures; printing expands them and restores their previous state afterwards. Each figure should answer one question, with live labels and a concise caption. Captions identify what is shown and where measurements came from, not how the page was developed.

AI win rates measure policy performance under a stated protocol. They do not establish rule balance, human difficulty or enjoyment. Preserve that distinction in both languages.

## Sources

- `actions.js`: [3Card Royale SDK](https://github.com/lucienzhu/3card-royale/blob/main/sdk/actions.js), Git blob `d28fe4ff64e2d07c0e4dfcac02c7826828b9381b` (MIT). The attribution line is added locally.
- `examples.json`: records 0, 1 and 9 from [nn-observations.json](https://github.com/lucienzhu/3card-royale/blob/main/tests/fixtures/nn-observations.json), Git blob `56d9ccd104b848526db9fe23929efc0bf75d0275`. Recorded teacher candidate indices: 52, 21 and 65. Candidate indices identify these source records only; the displayed action protocol uses stable tokens.
- Evaluation values: the article's complete-baseline table, backed by [raw experiment records](https://github.com/lucienzhu/3card-royale/tree/main/docs/experiments/complete-baseline). Keep the interactive chart and both language tables in sync when updating results.
- `flower.svg` and `flower-gold.svg` come from the game’s `v3/petal.svg` and `v3/petal-gold.svg`. Card art and the rank font load from the game’s Pages site under `/3card-royale/`. Mount the game there when previewing offline.
- Figure 3 reads all 52 names from the game's `v3/landmarks.js` in card ID order. The rank picker begins with four aces, then steps through 2–K. The four ace labels in `_tools/3card-native-figures.py` are a fallback when scripts are disabled. Keep these and the opening-hand text in sync with the game when reassigning landmarks.
- The browser captures use [the released game](https://github.com/lucienzhu/3card-royale/tree/d735256273db48bedb15cf3b8db5b436b8cdb61b). Open `play.html?seed=17&first=1&lang=en` or switch to `zh-CN`. Turn off card animations before capturing. On the first defense choose 2♥, 8♣ and 8♦. The gold card represents 8♠. Capture at 440 × 701 CSS pixels at 2× in light and circuit-board modes.
- Replay the same seed with `new GK.Game(17,{first:1})`, calling `aiStep()` for both players until the match ends. The 86 plays span 45 rounds and 11 games (7–4). Four fives win the first Ace challenge. Use the in-game PNG export for the share image. In the opening replay, substitute 7♥ for the wild card to show the alternate defense.
- `training-history.json`: all 40 epochs from [the autoregressive training run](https://github.com/lucienzhu/3card-royale/blob/main/models/structured-policy/history.json). Epoch 16 has the lowest recorded validation loss. The chart marks that minimum directly, compares it with the last epoch, and provides the full table. It does not retrain or interpolate measurements.
- Embedded ladder: `_data/royale_ladder.json` preserves the official leaderboard's 2026-11-01 snapshot, including opponent batches and measured latency. GitHub handles come from the policy registry; both source URLs are stored with the data. `_includes/royale-ladder.html` renders seven policies in both languages without JavaScript. Each Play link uses the production `play.html?lang=…&policy=…` route. The date and current-ladder link distinguish the snapshot from live results. The 240 rated games count each game once; reference statistics are the opposite side of those same games.

## Validation

Run `node js/royale-article/verify.cjs` from the repository root. This checks all fixture state values, each legal action and every allowed prefix against the pinned SDK, plus the chart's numbers against both article tables. Set `ROYALE_GAME` to the path of the game repository to check the no-script aces against the game’s landmark data and confirm the presence of all 15 printable PDFs.

Build and preview using the site's normal Jekyll workflow. The scripts are loaded only by the two article pages, via `extra_js_bottom`. Browser checks cover English/Chinese at 320, 390, 768 and 1440 pixels; card/bit linking; prefix steps; opponent selection; day/night switching; sharing views; recorded epoch values; keyboard focus; no-JavaScript fallback; and print output.
