"""Build round2.html: the 2026-12-17 text-only / image-only controlled retest (Media Generation series 06).

Inputs are the local round-2 archive (not in git). Outputs are round2.html plus posters and the tile
preview under assets/. Videos are played from the GitHub Release. Conditions are hidden until the
reader presses the reveal button, so the page can be watched blind first.
"""
import csv, html, os, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
A = os.path.join(ROOT, 'inbox/codex/2026-12-17-foundry-video-round2-final')
RES = f'{A}/round2/private/results'
REL = 'https://github.com/huqianghui/mindforge/releases/download/media-generation-2026-12-17-round2/'
TAG = 'https://github.com/huqianghui/mindforge/releases/tag/media-generation-2026-12-17-round2'
ART = 'https://github.com/huqianghui/mindforge/blob/main/Notes/Media-Generation/'
E = html.escape

def rd(p): return list(csv.DictReader(open(p, encoding='utf-8-sig')))
batches = rd(f'{RES}/batches.csv')
clips = {r['id']: r for r in rd(f'{RES}/clips.csv')}
works = {r['片号']: r for r in rd(f'{A}/作品清单.csv') if r['类别'] == '生成原片'}

SCENE = {'dance-turbo': '灰棚舞蹈 · H3 Max Turbo · 15 秒', 'dance-max': '灰棚舞蹈 · H3 Max · 15 秒',
         'dance-kl': '灰棚舞蹈 · Kling v3 Pro · 15 秒', 'dance-pro': '灰棚舞蹈 · LTX 2.5 Pro · 10 秒',
         'dance-fast': '灰棚舞蹈 · LTX 2.5 Fast · 20 秒', 'stage-max': '竖屏舞台 · H3 Max · 15 秒',
         'dialog-kl': '宇航员对白 · Kling v3 Pro · 15 秒', 'island-fast': '海岛航拍 · LTX 2.5 Fast · 20 秒（静音）'}
ORDER = ['dance-turbo', 'dance-max', 'dance-kl', 'dance-pro', 'dance-fast', 'stage-max', 'dialog-kl', 'island-fast']
COND = {'O': '原文原图', 'T': '只改文字', 'I': '只改画面', 'B': '两者都改'}
HUMAN_BATCH = {'01': '作者首选 01B', '02': '作者只给评语，未指定首选', '03': '作者：四条都不错，难分高下',
               '04': '作者：四条都不选，人物面部变形', '16': '作者首选 16A（未附理由）', '17': '作者首选 17C（未附理由）'}
HUMAN_CLIP = {'01A': '后段发型和五官变化明显，尤其眉毛、酒窝。', '01B': '发型、五官保持较好，踩点比 01C 好。',
              '01C': '发型、五官保持较好，踩点不如 01B。', '01D': '后段发型和五官变化明显，尤其眉毛、酒窝。',
              '02A': '嘴唇与台词没有对齐。', '02B': '前段嘴部被遮挡，无法判断同步；认可这种遮挡处理。',
              '02C': '额外背景音与环境相配，是加分点；嘴唇与台词没有对齐。', '02D': '嘴唇与台词没有对齐。',
              '04A': '人物面部变形。', '04B': '人物面部变形。', '04C': '人物面部变形。', '04D': '人物面部变形。'}

def sh(*a): subprocess.run(a, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

def assets():
    os.makedirs(f'{HERE}/assets/posters', exist_ok=True)
    for cid, w in works.items():
        out = f'{HERE}/assets/posters/r2-{cid}.jpg'
        if not os.path.exists(out):
            sh('ffmpeg', '-v', 'error', '-ss', f"{float(w['时长秒'])*0.45:.2f}", '-i', f"{A}/{w['路径']}",
               '-frames:v', '1', '-vf', 'scale=480:-2', '-q:v', '5', out)
    out = f'{HERE}/assets/previews/round2.webp'
    if not os.path.exists(out):
        sh('ffmpeg', '-v', 'error', '-ss', '50.4', '-t', '4', '-i', f'{A}/round2/private/beat03/03-踩点复看.mp4', '-an',
           '-vf', 'fps=10,scale=640:-2', '-c:v', 'libwebp_anim', '-loop', '0', '-q:v', '60', out)
    out = f'{HERE}/assets/posters/r2-03-beat-replay.jpg'
    if not os.path.exists(out):
        sh('ffmpeg', '-v', 'error', '-ss', '51.79', '-i', f'{A}/round2/private/beat03/03-踩点复看.mp4',
           '-frames:v', '1', '-vf', 'scale=960:-2', '-q:v', '4', out)

def card(cid, arm):
    w = works[cid]; c = clips[cid]
    note = HUMAN_CLIP.get(cid)
    return f'''<figure class="card"><video controls playsinline preload="none" poster="assets/posters/r2-{cid}.jpg"><source src="{REL}r2-{cid}.mp4" type="video/mp4"></video>
<figcaption><div class="ttl">{cid} <span class="cond">· {COND[arm]}</span></div>
<div class="kv"><span>实际</span>{E(w['画幅'])} · {float(w['帧率']):.0f} fps · {float(w['时长秒']):.3f} 秒 · {E(w['音轨'])}</div>
<div class="kv cond"><span>评分</span>{float(c['adherence']):.1f} / {float(c['visual']):.1f} / {float(c['temporal']):.1f} / {float(c['motion']):.1f} <small>遵循 / 画质 / 时间 / 运动，四次换序中位数</small></div>
<div class="kv cond"><span>机器</span>四次换序中被选 {c['votes']} 次</div>
{f'<div class="kv"><span>作者</span>{E(note)}</div>' if note else ''}
<a class="dl" href="{REL}r2-{cid}.mp4">下载原片</a></figcaption></figure>'''

def section(b):
    arms = {b[k]: k for k in 'OTIB'}
    ids = sorted(arms)
    picks = '、'.join(b[f'order{i}'] for i in range(1, 5))
    human = HUMAN_BATCH.get(b['batch'], '未人工评审')
    mapping = ' · '.join(f'{cid} = {COND[arms[cid]]}' for cid in ids)
    extra = ''
    if b['batch'] == '03':
        extra = f'''<div class="card" style="max-width:900px;margin-top:14px"><video controls playsinline preload="none" poster="assets/posters/r2-03-beat-replay.jpg"><source src="{REL}r2-03-beat-replay.mp4" type="video/mp4"></video>
<figcaption><div class="ttl">第 03 批踩点回放（衍生合辑，保留原声原速）</div><div class="kv">四段按 03A–03D 排列，起点约 0、15.08、30.17、45.25 秒。绿色竖线是音乐主拍，橙色圆点是全身减速或换向的时刻，由逐帧姿态估算，可能漏掉短促动作。03D 的高踢在合辑约 51.8 秒，与主拍相差不足一帧。</div><a class="dl" href="{REL}r2-03-beat-replay.mp4">下载回放</a></figcaption></div>'''
    return f'''<section class="grp" id="b{b['batch']}"><h3>第 {b['batch']} 批 · 第 {b['rep']} 次生成<button class="sync" onclick="syncPlay(this)">▶ 同步播放这一组</button></h3>
<div class="grid">{''.join(card(cid, arms[cid]) for cid in ids)}</div>
<p><b>人工：</b>{E(human)}。<span class="cond"><b>机器四次换序选择：</b>{E(picks)}。<b>条件：</b>{E(mapping)}。</span></p>{extra}</section>'''

def build():
    assets()
    css = open(os.path.join(HERE, 'style.css')).read() + '''
.cond{display:none}.reveal .cond{display:inline}.reveal div.cond{display:block}
.revealbtn{font:inherit;padding:6px 14px;border:1px solid var(--acc);background:var(--acc);color:#fff;border-radius:6px;cursor:pointer;margin:6px 0 10px}
.scene{margin-top:34px}.grp .grid{grid-template-columns:repeat(auto-fill,minmax(260px,1fr))}'''
    by = {}
    for b in batches: by.setdefault(b['case'], []).append(b)
    body = f'''<p class="lede">上一轮把修订文字和修订图一起交给视频模型，分不清改善来自哪一边。这一轮每个场景拍四种做法——原文原图、只改文字、只改画面、两者都改——每种独立生成三次，5 款模型、8 组场景共 96 条原片。每批四条用 A–D 匿名编号，下一批重新分配。<b>可以先不揭晓，自己看、听、选一遍</b>，再按下面的按钮看每条的制作条件和机器评分。</p>
<button class="revealbtn" onclick="document.body.classList.toggle('reveal');this.textContent=document.body.classList.contains('reveal')?'隐藏制作条件与机器评分':'揭晓制作条件与机器评分'">揭晓制作条件与机器评分</button>
<h2>怎么读这一页</h2><ul class="find">
<li><b>人工评审只覆盖 6 批</b>（01、02、03、04、16、17），其余 18 批未人工评审，数值分一项都没有填。页面上的"作者"一栏只是原话摘录。</li>
<li><b>机器评审</b>是 GPT‑6.3 Astra 对每批四条做四次换序，每条在四个位置各出现一次；它只看抽帧（常规每 0.5 秒一帧，后半段加密到 0.25 秒），不听声音、不判口型。同一批四次选择看的是同样四条片，不是独立样本。</li>
<li><b>四种做法都带图</b>：对照组用上一轮未编辑的真实帧，改图组用 GPT Image 2.6 编辑过的同一帧，放在同一个位置（尾帧或第二张参考图）。差值只说明"在已有图像约束下，编辑这张图"的作用。</li>
<li><b>自动转写</b>：12 条对白都逐词命中台词；口型、声线和情绪另需人工判断。</li>
<li><b>费用</b>按 2026 年 11 月历史公开单价乘媒体时长估算，96 条约 221.93 美元，不含 Astra，未核账单。</li></ul>
<h2>按场景看</h2>'''
    for case in ORDER:
        body += f'<div class="scene"><h2>{E(SCENE[case])}</h2>' + ''.join(section(b) for b in by[case]) + '</div>'
    open(os.path.join(HERE, 'round2.html'), 'w').write(f'''<!doctype html><html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>第二轮 · 只改文字还是只改画面</title>
<style>{css}</style></head><body><main><a class="back" href="index.html">← 全部测试</a><h1>第二轮 · 只改文字还是只改画面</h1>{body}
<footer>96 条原片和第 03 批踩点回放存放在 <a href="{TAG}">GitHub Release</a>，全部为 AI 生成视频；真人舞蹈片的首帧或参考图来自作者本人照片。机器评分只看抽帧，人工意见只覆盖 6 批，不能推算通过率。文章见 <a href="{ART}">Media Generation 系列</a>。</footer>
</main><script>function syncPlay(b){{const v=[...b.closest('section').querySelectorAll('.grid video')];
v.forEach(x=>{{x.preload='auto';x.currentTime=0}});Promise.all(v.map(x=>x.play().catch(()=>{{}})));}}</script></body></html>''')
    print('built round2.html')

if __name__ == '__main__': build()
