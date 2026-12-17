"""Build retest.html: the 2026-12-17 keyframe-correction retest (Media Generation series 05).

Inputs are the local retest archive (not in git); outputs are retest.html plus posters,
edit boards and the tile preview under assets/. Videos are played from the GitHub Release.
"""
import csv, html, json, os, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
X = os.path.join(ROOT, 'inbox/codex/2026-12-17-foundry-video-retest-materials/experiment')
REL = 'https://github.com/huqianghui/mindforge/releases/download/media-generation-2026-12-17/'
TAG = 'https://github.com/huqianghui/mindforge/releases/tag/media-generation-2026-12-17'
ART = 'https://github.com/huqianghui/mindforge/blob/main/Notes/Media-Generation/Media-Generation%E7%B3%BB%E5%88%9705%EF%BC%9A%E7%94%A8%E5%85%B3%E9%94%AE%E5%B8%A7%E7%BA%A0%E9%94%99%E9%87%8D%E6%8B%8D%E9%95%BF%E9%95%9C%E5%A4%B4.md'
E = html.escape

rows = {r['run_id']: r for r in csv.DictReader(open(f'{X}/review/results.csv', encoding='utf-8-sig'))}
audit = json.load(open(f'{X}/review/audit.json'))['groups']
ARM = {'A': 'A · 同期原片', 'R': 'R · 原请求重抽', 'D': 'D · 诊断修帧后重拍'}

# (id, title, 观察提示, 加密抽帧后的判断, 尾帧/参考的用法)
GROUPS = [
 ('dance-turbo', 'H3 Max Turbo 灰棚舞蹈 · 15 秒', '留意 5–8 秒的额发和鬓角，再比较末段的脚步。',
  'A 和 R 跳到中段都长出额前垂发和长鬓角，D 的短发从中段保持到收尾，这是外观改善最清楚的一组。D 在 3–6 秒重复开臂屈膝，运动分没有同步领先，响指和持续滑步待核。', '编辑图作尾帧'),
 ('dialog-kl', 'Kling v3 Pro 宇航员对白 · 15 秒', '镜头从身后绕到侧面，观察人物说话时损坏的面板还剩多少在画面里；单独打开 D 听第二句。',
  'D 的人物和冒烟的面板在 9–15 秒持续同框，A 绕到更正面、嘴部动作也更明显。三条机器转写都完整命中台词，但 D 第二句（13.33–14.96 秒，连续 40 帧）嘴形几乎不变，口型未通过。', 'A 的开场作首帧、编辑图作尾帧，从文生改为图生'),
 ('island-fast', 'LTX 2.5 Fast 海岛航拍 · 20 秒（无声）', '留意第一次看见内陆水面的时刻，跟着瀑布上沿判断相机怎样越过山脊。',
  'D 的瀑口近景和最终圆形湖面最清楚，但它沿用 A 的开场，10.88 秒越瀑之前已能看到后方青绿色水带。R 把内陆水面藏到 14–15 秒，"先遮后露"更好，三轮盲评两次选 R。两条的水路是否连贯都无法确认。', 'A 的开场作首帧、编辑图作尾帧，从文生改为图生'),
 ('dance-max', 'H3 Max 灰棚舞蹈 · 15 秒', '先看双鞋何时入画。A 在 8.25 秒、D 在 7.50 秒各有一次短促的踢腿。',
  'D 约 2.25 秒双鞋已清楚入画，留给全身表演的时间更长。A 在 8.25 秒踢到肩以上，幅度超过 D 在 7.50 秒的伸腿——这一下正好落在半秒抽帧之间，盲评没看到。', '编辑图作尾帧'),
 ('dance-kl', 'Kling v3 Pro 灰棚舞蹈 · 15 秒', '比较 D 的 4.50 和 5.50 秒踢腿、A 的 8.75 秒高度，以及 12 秒附近的重心变化。',
  'A 在 11.5–12.75 秒下蹲撑地，D 有更多连续换步和转身。D 两次伸腿在 4.50、5.50 秒，早于指定的 6–9 秒，幅度也低于 A 在 8.75 秒脚尖过头顶的高踢。', '编辑图作尾帧'),
 ('stage-max', 'H3 Max 单束顶光舞台 · 15 秒（参考生）', '比较高踢次数、转身与横扫时的画面边缘。D 使用了第二张全身参考图。',
  'D 在 2.75–2.875 和 4.375 秒两次踢至头部附近，但 A 和 R 也有高踢。D 更符合单束顶光要求，展臂出框与踮脚仍有不足。', '编辑图作第二张主体参考'),
 ('dance-pro', 'LTX 2.5 Pro 灰棚舞蹈 · 10 秒', '观察前踢时支撑脚是否入画，再看 6 秒左右转身时的面部细节。',
  'D 的前踢和转身更完整，5.5–7.5 秒依次见正面、侧面、背面、另一侧和回正。首踢时支撑脚出框，末尾双脚抬跟只清楚看到约 0.2 秒。', '编辑图作尾帧'),
 ('dance-fast', 'LTX 2.5 Fast 灰棚舞蹈 · 20 秒', '注意拉远占用的时间，再看 14–17 秒的转向和最后两秒的脚步。',
  'D 在 14–17 秒附近有更明确的背转。要求 3.5 秒前拉至全身，D 实际约 6 秒才见双鞋，A 在约 3 秒已拉远。', '编辑图作尾帧'),
]

def sh(*a): subprocess.run(a, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

def assets():
    for d in ('posters', 'inputs', 'previews'): os.makedirs(f'{HERE}/assets/{d}', exist_ok=True)
    for g, *_ in GROUPS:
        for a in 'ARD':
            out = f'{HERE}/assets/posters/retest-{g}-{a}.jpg'
            if not os.path.exists(out):
                dur = float(rows[f'{g}-{a}']['duration'])
                sh('ffmpeg', '-v', 'error', '-ss', f'{dur*0.45:.2f}', '-i', f'{X}/videos/{g}-{a}.mp4',
                   '-frames:v', '1', '-vf', 'scale=640:-2', '-q:v', '4', out)
        out = f'{HERE}/assets/inputs/retest-{g}-edit.jpg'
        if not os.path.exists(out):
            sh('ffmpeg', '-v', 'error', '-i', f'{X}/review/boards/{g}-edit.jpg', '-vf', 'scale=1200:-2', '-q:v', '4', out)
    out = f'{HERE}/assets/previews/retest.webp'
    if not os.path.exists(out):
        sh('ffmpeg', '-v', 'error', '-ss', '4', '-t', '4', '-i', f'{X}/comparison.mp4', '-vf', 'fps=10,scale=640:-2',
           '-c:v', 'libwebp_anim', '-loop', '0', '-q:v', '60', out)

def card(g, a, w):
    r = rows[f'{g}-{a}']; m = audit[g]['medians'][a]
    picks = audit[g]['winners']
    n = sum(1 for p in picks if p == a)
    e2e = '轮询中断，耗时含空档' if r['timing_interrupted'] == 'True' else f"端到端 {float(r['end_to_end_s']):.0f} 秒"
    src = f'{REL}retest-{g}-{a}.mp4'
    return f'''<figure class="card"><video controls playsinline preload="none" poster="assets/posters/retest-{g}-{a}.jpg"><source src="{src}" type="video/mp4"></video>
<figcaption><div class="ttl">{E(ARM[a])}</div>
<div class="kv"><span>实际</span>{E(r['resolution'])} · {float(r['fps']):.0f} fps · {float(r['duration']):.3f} 秒 · {'有音轨' if r['audio']=='True' else '无音轨'}</div>
<div class="kv"><span>耗时</span>{e2e}</div>
<div class="kv"><span>估算</span>${float(r['estimated_usd']):.2f}（历史单价 × 实测秒数）</div>
<div class="kv"><span>评分</span>{' / '.join(map(str, m))} <small>指令 / 画质 / 时间 / 运动，三轮机器评分中间值</small></div>
<div class="kv"><span>盲评</span>三轮中被选 {n} 次</div>
<a class="dl" href="{src}">下载原片</a></figcaption></figure>'''

def prompt(g, a):
    return json.load(open(f'{X}/requests/{g}-{a}.json')).get('prompt', '')

def section(g, title, tip, judge, use):
    dec = json.load(open(f'{X}/review/{g}-decision.json'))
    picks = ' / '.join(audit[g]['winners'])
    img = audit[g]['applied_image']; ok = audit[g]['static_pass']
    cards = ''.join(card(g, a, None) for a in 'ARD')
    return f'''<section class="grp" id="{g}"><h3>{E(title)}<button class="sync" onclick="syncPlay(this)">▶ 同步播放这一组</button></h3>
<p><b>看哪里：</b>{E(tip)}</p><div class="grid">{cards}</div>
<p><b>三轮盲评：</b>{picks}。<b>逐帧复核：</b>{E(judge)}</p>
<details><summary>关键帧怎么改的（{E(use)}；实际采用 {E(img.replace('.jpg',''))}，静帧核验{'通过' if ok else '未通过'}）</summary>
<div class="inputs" style="grid-template-columns:1fr"><figure><img loading="lazy" src="assets/inputs/retest-{g}-edit.jpg" alt="{E(title)} 实帧与编辑图"><figcaption>左起：A 中抽出的实帧、GPT Image 2.6 编辑版（AI 编辑图）。本地拼接。</figcaption></figure></div>
<p><b>Astra 初诊：</b>{E(dec.get('fault',''))}</p></details>
<details><summary>A / R 的请求原文</summary><pre>{E(prompt(g,'A'))}</pre></details>
<details><summary>D 的请求原文</summary><pre>{E(prompt(g,'D'))}</pre></details></section>'''

def build():
    assets()
    css = open(os.path.join(HERE, 'style.css')).read()
    toc = ''.join(f'<li><a href="#{g}">{E(t)}</a></li>' for g, t, *_ in GROUPS)
    body = f'''<p class="lede">系列 03 每个配置只抽一条。这一页是 2026 年 12 月的复测：同样五款视频模型、八组最难的长镜头，每组三条——A 是同期原片，R 用和 A 完全相同的请求再抽一次，D 是 GPT‑6.3 Astra 看过 A 的抽帧、定位失败的时刻，GPT Image 2.6 修改从 A 抽出的关键帧，再交回同一个视频模型重拍。三条放在一起，才分得清"纠错带来的"和"运气好抽到的"。</p>
<h2>先看三栏对照</h2>
<div class="card" style="max-width:1000px"><video controls playsinline preload="none" poster="assets/posters/retest-dance-turbo-D.jpg"><source src="{REL}retest-comparison.mp4" type="video/mp4"></video>
<figcaption><div class="ttl">125 秒三栏同步对照 · 左 A / 中 R / 右 D · 静音</div><div class="kv">按八组顺序依次播放；要听原生声音，打开下面各组的单条原片。</div><a class="dl" href="{REL}retest-comparison.mp4">下载（约 61 MB）</a></figcaption></div>
<h2>怎么读这一页</h2><ul class="find">
<li><b>盲评是机器偏好，不是成功率。</b>每组三轮盲评都由 GPT‑6.3 Astra 完成，循环换序让每条片在三个位置各出现一次。24 次选择里 D 20 次、A 和 R 各 2 次；但这是同一评审模型对同一批片子的重复观察，每个条件只有一条 D，Astra 还参与了诊断。</li>
<li><b>评分</b>四项为指令遵循、画质、时间一致、运动，1–5 分，依据是每半秒一帧的静帧。音画同步没有评分，声音没有人工听审。</li>
<li><b>半秒抽帧会漏动作。</b>舞蹈另按每秒约 8 帧复查了 2,172 个时点，H3 Max 和 Kling 原片的高踢都落在盲评抽帧之间。每组下方的"逐帧复核"以复查结果为准。</li>
<li><b>8 张实际送入视频模型的编辑图，只有 3 张通过了 Astra 的静帧检查。</b>其余 5 张仍有脸部、鞋跟或视线问题，实验照样用它们拍了 D，结果原样保留。</li>
<li><b>估算费用</b>按 2026 年 11 月的历史公开单价乘实测时长，24 条视频合计约 55.48 美元，不含 Astra 和改图，未核账单。</li>
</ul><ol>{toc}</ol>
<h2>八组样片</h2>{''.join(section(*g) for g in GROUPS)}'''
    open(os.path.join(HERE, 'retest.html'), 'w').write(f'''<!doctype html><html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>复测 · 关键帧纠错重拍长镜头</title>
<style>{css}</style></head><body><main><a class="back" href="index.html">← 全部测试</a><h1>复测 · 关键帧纠错重拍长镜头</h1>{body}
<footer>原片存放在 <a href="{TAG}">GitHub Release</a>，全部为 AI 生成视频；真人舞蹈片的首帧或参考图来自作者本人照片。评分和盲评都是机器对静帧的判断，每个条件一条，不是排名；音画同步与人工可用性未评。文章见 <a href="{ART}">Media Generation 系列 05</a>。</footer>
</main><script>function syncPlay(b){{const v=[...b.closest('section').querySelectorAll('video')];
v.forEach(x=>{{x.preload='auto';x.currentTime=0}});Promise.all(v.map(x=>x.play().catch(()=>{{}})));}}</script></body></html>''')
    print('built retest.html')

if __name__ == '__main__': build()
