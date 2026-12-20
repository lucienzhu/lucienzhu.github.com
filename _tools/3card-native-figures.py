#!/usr/bin/env python3
"""Build bilingual, semantic article figures from checked-in assets and measurements.
Run from any working directory. Product captures come from the match documented
in js/royale-article/README.md.
"""
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / '_includes/royale-native'
OUT.mkdir(exist_ok=True)
GAME = 'https://lucienzhu.github.io/3card-royale/'
SUIT_KEYS = ('spade','heart','club','diamond')
FLOWER = '/js/royale-article/flower.svg'
SUITS = '♠♥♣♦'
RANKS = list('23456789') + ['10','J','Q','K','A']
HISTORY = json.loads((ROOT / 'js/royale-article/training-history.json').read_text())

def flower(cls=''):
    src = FLOWER.replace('flower.svg', 'flower-gold.svg') if cls == 'rn-gold' else FLOWER
    return f'<img class="rn-flower {cls}" src="{src}" alt="" width="48" height="48">'

def card(value=None, wild=False):
    if value is None:
        return f'<span class="rn-card rn-back" aria-label="{L("牌背", "Face-down card")}">{flower()}</span>'
    rank, suit = RANKS[value % 13], SUITS[value // 13]
    key = SUIT_KEYS[value // 13]
    plate = f'/3card-royale/v3/landmarks/{key}-{rank}.svg'
    classes = 'rn-card' + (' rn-red' if suit in '♥♦' else '') + (' rn-wild' if wild else '')
    name = rank + suit + (L(' 花牌',' wild') if wild else '')
    return (f'<span class="{classes}" data-suit="{suit}" data-rank="{rank}" '
            f'style="--plate:url({plate})" aria-label="{name}"><b>{rank}</b><span>{suit}</span></span>')

def cards(values, wild=None):
    return '<div class="rn-cards">' + ''.join(card(i, i == wild if wild is not None else False) for i in values) + '</div>'

def label(zh,en):
    return f'<span class="rn-label">{L(zh,en)}</span>'

def title(zh,en):
    return f'<h3>{L(zh,en)}</h3>'

def box(zh,en,body,cls=''):
    return f'<div class="rn-box {cls}">{title(zh,en)}{body}</div>'

def save(name,body):
    (OUT/f'{name}-{LANG}.html').write_text(body+'\n')

def capture(name, width, height, alt):
    src = f'/img/blog/3card-royale/v3-{name}-{LANG}.png'
    return (f'<a class="rn-capture" href="{src}" target="_blank" rel="noopener">'
            f'<img src="{src}" width="{width}" height="{height}" loading="lazy" decoding="async" alt="{alt}"></a>')

for LANG in ('en','zh'):
    def L(zh,en): return zh if LANG == 'zh' else en
    locale = L('zh-CN','en')
    alt = L('深圳花牌，深圳湾上方的两张 A 和金色红桃 2。进入游戏首页。',
            '3Card Royale. Two aces and the gold 2 of hearts above Shenzhen Bay. Visit the game.')
    save('cover', f'<a class="rn-bay-cover" href="{GAME}?lang={locale}">'
         f'<img src="/img/blog/3card-royale/v3-cover-{LANG}.png" width="1200" height="640" fetchpriority="high" alt="{alt}"></a>')

    zone_data = [
      ('rival-hand','对手手牌','Rival hand',cards([None]*5),'暗牌，只有对手知道。','Private: only your rival knows these cards.'),
      ('rival-wounds','对手伤牌','Rival wounds',cards([50,27]),'公开；对手也可以将它们打出。','Public; your rival can play these too.'),
      ('attack','进攻','Attack',cards([0,2,12]),'本次攻防中已经亮出的进攻牌。','Cards revealed by the attacker in this encounter.'),
      ('deck','牌堆','Draw pile',cards([None]),'从这里摸牌、补牌或换牌。弃牌移出桌面。','Draw, refill or swap from here. Discards leave the table.'),
      ('defense','防守','Defense',cards([30,4,22]),'防守方看过进攻牌后作出应对。','The defender responds after seeing the attack.'),
      ('your-wounds','你的伤牌','Your wounds',cards([19,37]),'可与手牌一起出；用掉后原位补牌，伤害不减少。','Playable with your hand. Refilled after use; wound count stays the same.'),
      ('your-hand','你的手牌','Your hand',cards([3,7,14,23,32,40,42,47]),'开局 8 张，轮末补至 8 张。','Start with eight; refill to eight at the end of a round.')]
    zones=''
    for key,zh,en,art,desc_zh,desc_en in zone_data:
        zones+=f'<div class="rn-zone rn-zone-{key}"><details><summary>{L(zh,en)}</summary><p>{L(desc_zh,desc_en)}</p></details>{art}</div>'
    save('card-zones',f'<div class="rn-zone-map">{label("牌桌示意", "The table")}{title("牌区与信息", "Card zones and visibility")}<div class="rn-zone-grid">{zones}</div></div>')

    # Four aces if scripting is off. The live gallery uses the game's 52 names.
    landmarks = [
        (12,'华润大厦','China Resources Tower'),
        (25,'欢乐港湾·湾区之光','Bay Glory at OH Bay'),
        (38,'深圳市民中心','Shenzhen Civic Center'),
        (51,'深圳湾公园','Shenzhen Bay Park')]
    gallery = ''
    for value,zh,en in landmarks:
        key = SUIT_KEYS[value // 13] + '-A'
        gallery += (f'<a href="{GAME}deck.html?lang={locale}&amp;view=all&amp;card={key}">'
                    f'{card(value)}<span>{L(zh,en)}</span></a>')
    controls = ''.join(f'<button type="button" aria-pressed="{str(r == "A").lower()}">{r}</button>'
                       for r in [RANKS[-1], *RANKS[:-1]])
    save('identity',f'''<div class="rn-atlas" data-native="atlas">
      <div class="rn-toolbar">{title('深圳五十二景','52 views of Shenzhen')}<a href="{GAME}deck.html?lang={locale}&amp;map=all">{L('查看地图','Map')}</a></div>
      <div class="rn-controls" role="toolbar" aria-label="{L('按点数看牌','Choose a rank')}" hidden>{controls}</div>
      <div class="rn-landmarks" aria-live="polite" aria-atomic="true">{gallery}</div>
    </div>''')

    palette = [('#C5416B','苞片','Bract'),('#F2CD5D','花心','Heart'),
               ('#EAF0EC','日间牌桌','Day table'),('#1B2B26','夜间牌桌','Night table')]
    swatches = ''.join(f'<div><i style="background:{c}"></i><span>{L(z,e)}</span><code>{c}</code></div>' for c,z,e in palette)
    save('design-system',f'''<div data-native="theme" class="rn-theme" data-tone="light">
      <div class="rn-toolbar">{title('花牌的变化','The wild card')}<div class="rn-controls" hidden><button type="button" data-tone="light" aria-pressed="true">{L('日间','Light')}</button><button type="button" data-tone="dark" aria-pressed="false">{L('夜间','Dark')}</button></div></div>
      <div class="rn-theme-stage">
        <div class="rn-lockup">{flower()}<strong>{L('深圳花牌','3Card Royale')}</strong></div>
        <div class="rn-cards">{card(12)}{card(38)}<span class="rn-change">{card(13, True)}{card(25, True)}</span></div>
        <div class="rn-controls" hidden><button type="button" class="rn-convert" aria-pressed="false" data-revert="{L('还原为红桃 2','Restore the 2 of hearts')}">{L('变成红桃 A','Play as the ace of hearts')}</button></div>
      </div>
      <div class="rn-swatches">{swatches}</div>
    </div>''')

    save('finale',capture('result',784,988,L('你，开花了。第一次冲 A 成功。决胜手是四张 5，末局伤势为你 2，对手 5。',
          'You, in bloom. First Ace attempt won with four fives. Final wounds were two to five.')))

    save('wounds',f'''<div class="rn-wounds">{title('用伤牌出牌，伤害不变','Play a wound. Keep the wound count.')}
      <div class="rn-wound-process"><div class="rn-wound-step"><div class="rn-play-union"><div>{label('手牌','Hand')}{cards([4,31])}</div><span class="rn-plus" aria-hidden="true">+</span><div>{label('伤牌','Wound')}{cards([19])}</div></div><div class="rn-bracket"></div><strong>{L('顺子 · 2 分','Straight · 2 points')}</strong></div>
      <div class="rn-flow-link" aria-hidden="true">→</div>
      <div class="rn-wound-step">{label('原伤牌位补牌','Refill the same wound slot')}<div class="rn-refill-slot">{card(50)}</div><strong>{L('仍是 1 伤','Still 1 wound')}</strong></div></div>
    </div>''')

    encounters=[]
    for n in (1,2):
        attacker = L('你','You') if n == 1 else L('对手','Rival')
        defender = L('对手','Rival') if n == 1 else L('你','You')
        attacker_flower = flower() if n == 1 else flower('rn-gold')
        defender_flower = flower('rn-gold') if n == 1 else flower()
        encounters.append(f'''<div class="rn-encounter"><span class="rn-encounter-number">0{n}</span><div class="rn-encounter-chain"><div class="rn-stage"><span class="rn-person">{attacker_flower}{attacker}</span><strong>{L('进攻','Attack')}</strong></div><span class="rn-arrow" aria-hidden="true">→</span><div class="rn-stage"><span class="rn-person">{defender_flower}{defender}</span><strong>{L('防守','Respond')}</strong></div><span class="rn-arrow" aria-hidden="true">→</span><div class="rn-stage rn-resolve"><strong>{L('结算','Resolve')}</strong><span>{L('伤害 / 换牌','Wounds / swaps')}</span></div></div><div class="rn-exit"><span>{L('任一方 ≥ 5 伤','Either player ≥ 5 wounds')}</span><strong>{L('结束小局','Game over')}</strong></div></div>''')
    save('round-flow',f'''<div class="rn-round">{title('一轮，两次攻防','One round. Two encounters.')}
      {encounters[0]}<div class="rn-round-link"><span class="rn-down" aria-hidden="true">↓</span><span>{L('均 < 5 伤 · 交换攻守','Both < 5 wounds · switch roles')}<b>{L('不补手牌','No hand refill')}</b></span></div>
      {encounters[1]}<div class="rn-round-link"><span class="rn-down" aria-hidden="true">↓</span><span>{L('均 < 5 伤','Both < 5 wounds')}</span></div>
      <div class="rn-round-end"><strong>{L('双方手牌补至 8 张','Both hands refill to 8')}</strong><span>{L('下一轮','Next round')} →</span></div>
    </div>''')

    save('system-architecture',f'''<div class="rn-system">{title('策略的信息边界','What a policy can see')}
      <div class="rn-boundary-flow"><div class="rn-engine"><strong>GameCore</strong><span>{L('完整状态','Full state')}</span><div class="rn-visible-state">{L('己方手牌 + 公开信息','Own hand + public information')}</div><div class="rn-private-state">{L('对手手牌','Rival hand')}<br>{L('牌堆顺序','Deck order')}</div></div>
      <div class="rn-info-bridge"><strong>{L('玩家观察','Player observation')}</strong><span class="rn-line-arrow" aria-hidden="true"></span><span>336 {L('维','values')}</span></div>
      <div class="rn-policy"><strong>{L('普通策略','Ordinary policy')}</strong><span>{L('代码 / 整手评分 / 自回归','Code / scoring / autoregressive')}</span></div>
      <div class="rn-action-bridge"><strong>actions-v2</strong><span class="rn-line-arrow rn-reverse" aria-hidden="true"></span><span>{L('完整动作 → 校验并执行','Complete move → validate & execute')}</span></div></div>
      <div class="rn-godlike"><span>{L('对手当前手牌','Current rival hand')}</span><span class="rn-line-arrow" aria-hidden="true"></span><strong>Godlike</strong><small>{L('额外可见 · 不参与普通天梯','Extra access · outside the public-information ladder')}</small></div>
    </div>''')

    # Responsive curves: geometry scales; all chart type stays HTML at article size.
    def coord(record,key): return (record['epoch']-1)/39*800, 220-record[key]['loss']/.6*220
    polylines=''.join('<polyline class="rn-line-'+key+'" points="'+' '.join(f'{x:.3f},{y:.3f}' for x,y in [coord(r,key) for r in HISTORY])+'"/>' for key in ['train','val'])
    best_epoch=min(HISTORY, key=lambda r:r['val']['loss'])
    final_epoch=HISTORY[-1]
    best_x,best_y=coord(best_epoch,'val')
    comparison=''.join(f'''<div class="rn-loss-pair {'rn-selected-checkpoint' if r == best_epoch else ''}"><span>{L('第','Epoch ')}{r['epoch']}{L('轮','')}{' · '+L('保存','saved') if r == best_epoch else ''}</span><div><span class="rn-train-key">{L('训练','Train')}<b>{r['train']['loss']:.4f}</b></span><span class="rn-val-key">{L('验证','Validation')}<b>{r['val']['loss']:.4f}</b></span></div></div>''' for r in [best_epoch,final_epoch])
    save('structured-training',f'''<div class="rn-training">
      <div class="rn-toolbar">{title('训练与验证损失','Training and validation loss')}{label('交叉熵损失','Cross-entropy loss')}</div>
      <div class="rn-curve-legend"><span class="rn-train-key">{L('训练','Training')}</span><span class="rn-val-key">{L('验证','Validation')}</span></div>
      <div class="rn-plot"><div class="rn-y-labels"><span>0.6</span><span>0.3</span><span>0</span></div><div class="rn-plot-inner"><svg viewBox="0 0 800 220" preserveAspectRatio="none" role="img" aria-label="{L('训练损失持续降低；验证损失在第 16 轮最低，之后升高。','Training loss keeps falling. Validation loss is lowest at epoch 16, then rises.')}"><path class="rn-gridline" d="M0 0H800 M0 110H800 M0 220H800"/>{polylines}<line class="rn-epoch-line" x1="{best_x:.3f}" x2="{best_x:.3f}" y1="0" y2="220"/></svg><div class="rn-minimum" style="left:{best_x/8:.3f}%;top:{best_y:.3f}px"><i></i><span>{L('第 16 轮 · 验证最低','Epoch 16 · validation minimum')}<b>→ checkpoint</b></span></div><div class="rn-x-labels"><span style="left:0%">1</span><span style="left:23.077%">10</span><span style="left:48.718%">20</span><span style="left:74.359%">30</span><span style="left:100%">40</span></div></div></div>
      <p class="rn-axis-title">{L('训练轮数','Epoch')}</p><div class="rn-loss-comparison">{comparison}</div>
      <details class="rn-data"><summary>{L('40 轮实测数据','All 40 measured epochs')}</summary><table><thead><tr><th>{L('轮数','Epoch')}</th><th>{L('训练损失','Training loss')}</th><th>{L('验证损失','Validation loss')}</th></tr></thead><tbody>{''.join(f"<tr><th scope='row'>{r['epoch']}</th><td>{r['train']['loss']:.6f}</td><td>{r['val']['loss']:.6f}</td></tr>" for r in HISTORY)}</tbody></table></details>
    </div>''')

    recipes=[]
    for zh,en,decisions,epoch,loss_zh,loss_en in [('整手评分','Whole-move scoring','252,859',5,'合法整手交叉熵','Cross-entropy over legal moves'),('自回归','Autoregressive','252,906',16,'逐 token 交叉熵','Token cross-entropy')]:
        recipes.append(f'''<div class="rn-recipe"><h4>{L(zh,en)}</h4><div class="rn-pipeline-node"><strong>10,000 {L('小局','games')}</strong><span>{decisions} {L('决策','decisions')}</span></div><span class="rn-down" aria-hidden="true">↓</span><div class="rn-split"><span><b>8,000</b>{L('训练','Train')}</span><span><b>1,000</b>{L('验证','Validation')}</span><span><b>1,000</b>{L('测试','Test')}</span></div><span class="rn-down" aria-hidden="true">↓</span><div class="rn-pipeline-node"><strong>{L(loss_zh,loss_en)}</strong><span>256 → 128</span></div><span class="rn-down" aria-hidden="true">↓</span><div class="rn-checkpoint-node"><strong>{L('验证集选模','Validation selection')}</strong><span>{L('第','Epoch ')}{epoch}{L('轮','')} → ONNX</span></div></div>''')
    save('training-pipeline',f'''<div class="rn-pipeline">{title('两套训练，一套动作协议','Two training recipes. One action protocol.')}
      <p class="rn-pipeline-origin">SDK Code AI × SDK Code AI <span>{L('分别生成 · 种子不同','Generated separately · different seeds')}</span></p>
      <div class="rn-recipe-pair">{''.join(recipes)}</div><div class="rn-merge-lines" aria-hidden="true"></div><div class="rn-protocol-node"><strong>actions-v2</strong><span>{L('浏览器对战 / 统一评估','Browser play / shared evaluation')}</span></div>
    </div>''')

    save('arena-flow',f'''<div class="rn-arena-flow">{title('从策略到对手','From policy to opponent')}
      <div class="rn-submission-chain"><div class="rn-pipeline-node"><strong>{L('本地验证','Local validation')}</strong><span>4 {L('局','games')}</span><code>validation.json</code></div><span class="rn-arrow" aria-hidden="true">→</span><div class="rn-pipeline-node"><strong>PR · CI</strong><span>{L('合法且可运行','Legal & runnable')}</span></div><span class="rn-arrow" aria-hidden="true">→</span><div class="rn-pipeline-node"><strong>{L('发布评分','Release evaluation')}</strong><span>3 {L('固定基准','frozen references')} × 20 {L('局','games')}</span></div></div>
      <div class="rn-publication"><span class="rn-down" aria-hidden="true">↓</span><strong>{L('60 局 → 暂定 Elo → 榜单与试玩','60 games → provisional Elo → leaderboard & play')}</strong></div>
    </div>''')

    # Preserve existing deep links while showing the opening, final play and shared result.
    views = [
        ('recap','换个出法','What if?', 'review-whatif',960,L(1840,1832),
         '首手试算，留下花牌，用一对 8 防守，从可换两次牌变成受 2 伤。',
         'Replay the opening. Saving the wild card and defending with a pair costs two wounds instead of earning two swaps.'),
        ('finish','决胜手','Final play', 'review-last-clip',960,L(940,936),
         '四张 5 赢过黑桃 6、7、8 同花顺，造成 2 伤。',
         'Four fives beat a straight flush of spades, dealing two wounds.'),
        ('highlight','分享战报','Share image', 'share',1080,1350,
         '我，开花了。分享战报记录了整场的 11 局、45 轮和决胜手。',
         'Me, in bloom. The share image records 11 games, 45 rounds and the winning play.')]
    controls, panels = [], []
    for i,(key,zh,en,name,width,height,alt_zh,alt_en) in enumerate(views):
        anchor = 'figure-share-' + key + ('-preview' if key == 'recap' else '') + L('', '-en')
        controls.append(f'<button type="button" data-share="{key}" aria-controls="{anchor}" aria-pressed="{str(i==0).lower()}">{L(zh,en)}</button>')
        img = capture(name, width, height, L(alt_zh, alt_en))
        panels.append(f'<section class="rn-share-panel" data-share="{key}" id="{anchor}"><h4>{L(zh,en)}</h4>{img}</section>')
    save('sharing', '<div data-native="sharing" class="rn-sharing">'
         f'<div class="rn-controls rn-share-tabs" hidden>{"".join(controls)}</div>{"".join(panels)}</div>')

# Native card data for the hand table. The SVG export tool also emits these fields.
hand_ids=[[0,16,46],[5,31,48],[4,18,45],[41,45,49],[4,5,6],[7,20,33],[5,18,31,44],[5,18,31,44,13]]
path=ROOT/'_data/royale_hands.json'
rows=json.loads(path.read_text())
for row,ids in zip(rows,hand_ids):
    row['cards']=[{'rank':RANKS[i%13],'suit':SUITS[i//13],'red':i//13 in [1,3],'wild':row['score']==7 and i==13} for i in ids]
path.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
print('Generated 24 bilingual native figures and hand data.')
