"""Build the Voice Live zh backchannel comparison page (static).

Inputs are the local experiment archive output/vl19-zh-backchannel (not in git);
the output is index.html next to this script. Audio plays from the GitHub Release.
"""
import array, html, json, math, os, wave

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
B = os.path.join(ROOT, 'output/vl19-zh-backchannel')
REL = 'https://github.com/huqianghui/mindforge/releases/download/voicelive-zh-backchannel-2026-12-22/'
ART = 'https://github.com/huqianghui/mindforge/blob/main/Azure/VoiceLive/'
E = html.escape

def segments(samples, sr, thr_db=-40.0, min_gap=0.25, min_len=0.12, fr=0.02):
    n = int(sr * fr); segs = []; cur = None
    for i in range(0, len(samples) - n, n):
        f = samples[i:i + n]
        rms = math.sqrt(sum(v * v for v in f) / n) or 1e-9
        t = i / sr
        if 20 * math.log10(rms / 32768) > thr_db:
            if cur and t - cur[1] <= min_gap: cur[1] = t + fr
            else:
                if cur: segs.append(cur)
                cur = [t, t + fr]
    if cur: segs.append(cur)
    return [(a, b) for a, b in segs if b - a >= min_len]

def merge(segs, gap=0.6):
    out = []
    for a, b in segs:
        if out and a - out[-1][1] <= gap: out[-1][1] = b
        else: out.append([a, b])
    return out

summary = {r['tag']: r for r in json.load(open(f'{B}/runs/summary.json'))}

def load(tag):
    d = json.load(open(f'{B}/runs/{tag}.json'))
    w = wave.open(f'{B}/runs/{tag}.wav'); sr = w.getframerate()
    raw = array.array('h', w.readframes(w.getnframes())); dur = w.getnframes() / sr
    return d, segments(raw[0::2], sr), segments(raw[1::2], sr), dur

TSPAN = {'u_cont': 30, 'u_breath': 30, 'u_pause': 40, 'i_en': 40, 'i_wait': 40, 'i_slow': 40}

def timeline(d, us, ai, dur):
    W, H, X0 = 420, 80, 34
    T = TSPAN[d['case']]
    x = lambda t: X0 + (W - X0 - 6) * min(t, T) / T
    p = [f'<svg class="tl" viewBox="0 0 {W} {H}" role="img" aria-label="说话时间线，0 到 {T} 秒">']
    p.append('<text x="0" y="25" class="lb">用户</text><text x="0" y="51" class="lb">AI</text>')
    for k in range(0, T + 1, 5):
        p.append(f'<line x1="{x(k):.1f}" y1="8" x2="{x(k):.1f}" y2="60" class="grid"/><text x="{x(k):.1f}" y="75" class="tk">{k}s</text>')
    for a, b in us:
        if a < T: p.append(f'<rect x="{x(a):.1f}" y="13" width="{max(1.5, x(b) - x(a)):.1f}" height="16" rx="2" class="u"/>')
    for a, b in ai:
        if a < T: p.append(f'<rect x="{x(a):.1f}" y="39" width="{max(1.5, x(b) - x(a)):.1f}" height="16" rx="2" class="a"/>')
    if any(b > T for a, b in ai):
        p.append(f'<text x="{W - 2}" y="51" class="more">…</text>')
    for e in d['events']:
        t = e['_t']
        if t > T: continue
        if e['type'] == '_inject':
            p.append(f'<line x1="{x(t):.1f}" y1="6" x2="{x(t):.1f}" y2="62" class="inj"/>')
        elif e['type'] == 'input_audio_buffer.speech_stopped':
            p.append(f'<line x1="{x(t):.1f}" y1="9" x2="{x(t):.1f}" y2="33" class="stop"><title>判停 {t:.1f}s</title></line>')
        elif e['type'] == 'response.created':
            p.append(f'<path d="M{x(t):.1f},37 l4,-6 l-8,0 z" class="rc"><title>开一轮回答 {t:.1f}s</title></path>')
        elif e['type'] == 'response.done' and e.get('response', {}).get('status') == 'cancelled':
            p.append(f'<text x="{x(t):.1f}" y="38" class="cx">×<title>这一轮被取消 {t:.1f}s</title></text>')
    p.append('</svg>')
    return ''.join(p)

def texts(d, ai):
    if d['system'] == 'rt':
        acc, order = {}, []
        for e in d['events']:
            if e['type'] == 'response.created':
                rid = e.get('response', {}).get('id', ''); acc[rid] = {'t': e['_t'], 'x': '', 's': None}; order.append(rid)
            elif e['type'] == 'response.audio_transcript.delta' and e.get('response_id') in acc:
                acc[e['response_id']]['x'] += e.get('delta', '')
            elif e['type'] == 'response.audio.delta' and e.get('response_id') in acc:
                acc[e['response_id']]['g'] = acc[e['response_id']].get('g', 0) + (e.get('delta_bytes') or 0) / 48000
            elif e['type'] == 'response.done':
                rid = e.get('response', {}).get('id', '')
                if rid in acc: acc[rid]['s'] = e.get('response', {}).get('status')
        played = {}
        for sg in d['segs']:
            played[sg['key']] = played.get(sg['key'], 0) + sg['end'] - sg['start']
        out = []
        for rid in order:
            r = acc[rid]; g = r.get('g', 0); pl = played.get(rid, 0)
            if g > 0 and pl < g - 0.3:
                tag = f'（生成的整轮，实际只播出 {pl:.1f} 秒就被打断）'
            elif r['s'] == 'cancelled':
                tag = '（被取消）'
            else:
                tag = ''
            out.append((r['t'], (r['x'].strip() or '（没来得及出声）') + tag))
        return out
    utt = merge(ai); out = []
    deltas = [(e['_t'], e.get('delta', '')) for e in d['events'] if e['type'] == 'session.output_transcript.delta']
    for a, b in utt:
        s = ''.join(t for tt, t in deltas if a - 1.2 <= tt < b + 0.3)
        if s.strip(): out.append((a, s.strip()))
    return out

def user_text(d):
    if d['system'] == 'rt':
        return ' / '.join(e.get('transcript', '') for e in d['events'] if e['type'] == 'conversation.item.input_audio_transcription.completed')
    return ''.join(e.get('delta', '') for e in d['events'] if e['type'] == 'session.input_transcript.delta').strip()

def metrics(r):
    m = []
    if r['case'].startswith('u_'):
        m.append(f"答完前出声 {r['n_short_during'] + r['n_long_during']} 次（短 {r['n_short_during']} / 长 {r['n_long_during']}，与候选人重叠 {r['n_overlap_during']}）")
        if r.get('reply_latency') is not None: m.append(f"答完到回应 {r['reply_latency']:.1f} 秒")
        if r['system'] == 'rt': m.append(f"答完前开轮 {r['responses_before_end']}，取消 {r['cancelled']}")
    else:
        if r['system'] == 'rt' and r.get('speech_started_after') is not None: m.append(f"判起 {r['speech_started_after']:.2f} 秒")
        if r.get('rates') and all(r['rates']): m.append('每秒字数 ' + ' → '.join(f'{v:.1f}' for v in r['rates']))
        if r.get('max_gap') and r['max_gap'] > 5: m.append(f"回答中途最长停顿 {r['max_gap']:.1f} 秒")
    return ' · '.join(m)

SYS = {'rt': '传统路径', 'live': 'GPT-Live-1.2'}
INS = {'default': '默认指令', 'bc': '加附和策略'}

def card(tag):
    d, us, ai, dur = load(tag); r = summary[tag]
    name = f"{SYS[r['system']]}" + (f" · {INS[r['instr']]}" if r['system'] == 'live' and r['case'].startswith('u_') else '') + f" · 第 {r['rep']} 次"
    tx = ''.join(f'<li><b>{t:.1f}s</b> {E(s)}</li>' for t, s in texts(d, ai))
    return f'''<figure class="card {r['system']}" id="{E(tag)}">
<figcaption class="hd"><span class="ttl">{E(name)}</span><a class="dl" href="{REL}{E(tag)}.m4a">下载</a></figcaption>
<audio controls preload="none" src="{REL}{E(tag)}.m4a"></audio>
{timeline(d, us, ai, dur)}
<div class="kv">{E(metrics(r))}</div>
<details><summary>AI 说了什么</summary><ol class="tx">{tx}</ol><p class="ut"><b>用户转写</b> {E(user_text(d))}</p></details>
</figure>'''

D1 = [('u_cont', '连续讲完', '同一段“微服务架构有三个优势……”一口气讲完，13 秒。'),
      ('u_breath', '每个要点后换气 0.4 秒', '同一段内容，每个要点之间停 0.4 秒，13.7 秒。'),
      ('u_pause', '每句后停 2 秒', '同一段内容，每句之间停 2 秒，19.8 秒。')]
D2 = [('i_en', '用户插一声“嗯”', 'AI 讲 Kubernetes 怎么调度 Pod，开口 3 秒后用户说“嗯。”'),
      ('i_wait', '用户插“嗯，等一下”', '同一场景，用户说“嗯，等一下。”'),
      ('i_slow', '用户插“慢一点，继续说”', '同一场景，用户说“慢一点，继续说。”')]
CLIPS = [('u_cont', '连续讲完'), ('u_breath', '换气 0.4 秒'), ('u_pause', '停 2 秒'), ('q_k8s', '提问：Kubernetes 调度'),
         ('i_en', '插话：嗯'), ('i_wait', '插话：嗯，等一下'), ('i_slow', '插话：慢一点，继续说')]


SCEN = {
 'u_cont': dict(t='连续讲完', q='候选人一口气讲、没有明显停顿时，AI 会不会出声',
   half='只能在判停后开一轮回答：第一句后开了一轮，0.6 秒内被候选人接着讲取消，日志里有、耳朵听不到；讲述中途始终安静',
   full='讲述中途就能出“嗯”这类短声，不等停顿，和候选人的声音重叠；默认指令下也会这样',
   ls=[('rt_u_cont_default_r1', '传统路径'), ('live_u_cont_default_r1', 'GPT-Live')]),
 'u_breath': dict(t='换气 0.4 秒', q='很短的换气会不会被当成“说完了”',
   half='和连续讲一样，开一轮又取消；换气太短，整轮回答来不及出声',
   full='附和落在换气处，或者和下一句的开头重叠；加附和策略后次数更多',
   ls=[('rt_u_breath_default_r1', '传统路径'), ('live_u_breath_bc_r3', 'GPT-Live 加附和策略')]),
 'u_pause': dict(t='停 2 秒', q='长停顿是在想下一点，还是答完了',
   half='每次停顿都开口说起一整轮回答（“好的，谢谢你的…”“请继续说…”），0.5～1.8 秒后被候选人接着讲打断；有两轮生成的是“我先记录到这里”“先说到这里就可以了”这样的收尾，只播出了开头',
   full='只出短声附和或“还有呢？”这样的催促，不接管话轮，等候选人说完才正式回应',
   ls=[('rt_u_pause_default_r2', '传统路径'), ('live_u_pause_default_r1', 'GPT-Live')]),
 'i_en': dict(t='AI 讲话时用户说“嗯”', q='用户的听者反馈会不会把 AI 打断',
   half='remove_filler_words 把“嗯”过滤掉，不判起，接着讲',
   full='接着讲',
   note='两边表现一样：这一类场景区分不了两种架构，也是 Semantic VAD v2 改进的方向',
   ls=[('rt_i_en_default_r1', '传统路径'), ('live_i_en_default_r1', 'GPT-Live')]),
 'i_wait': dict(t='用户说“嗯，等一下”', q='真正的打断：AI 怎么让出话轮',
   half='约 1.2 秒后判起、掐断播放，再开一轮新的回答“好的，我先停一下……”',
   full='不立刻静音，多讲 0.8～1 秒后在同一条输出里转成“好，你说”，问用户想停在哪一部分',
   ls=[('rt_i_wait_default_r1', '传统路径'), ('live_i_wait_default_r2', 'GPT-Live')]),
 'i_slow': dict(t='用户说“慢一点，继续说”', q='只想改表达方式、不想结束回答时，AI 怎么接',
   half='判起、停下，再开一轮从中断处接着讲，语速放慢；中间有一段空白',
   full='不停，整句插话期间一直在讲，1～2 秒后插一句“好，我放慢一点”，接着往下说，语速放慢',
   ls=[('rt_i_slow_default_r1', '传统路径'), ('live_i_slow_default_r1', 'GPT-Live')]),
}

def listen_links(ls):
    return '、'.join(f'<a href="#{E(t)}">{E(n)}</a>' for t, n in ls)

def scen_table():
    rows = []
    for k, v in SCEN.items():
        note = ('<br><small>' + E(v['note']) + '</small>') if v.get('note') else ''
        rows.append(f"<tr><td><a href=\"#{k}\">{E(v['t'])}</a></td><td>{E(v['q'])}</td><td>{E(v['half'])}</td>"
                    f"<td>{E(v['full'])}{note}</td><td>{listen_links(v['ls'])}</td></tr>")
    return ('<h2 id="scen">六个测试场景：半双工和原生全双工差在哪</h2>'
            '<p class="desc">前三个是候选人在说，看 AI 出不出声；后三个是 AI 在说，看用户插话后 AI 怎么接。'
            '传统路径是半双工：出声之前必须先判停、开一轮回答，被打断就停下重开。'
            'GPT-Live 是原生全双工：听的时候可以出声，说的时候仍在听，不需要先判停。</p>'
            '<div class="tw"><table class="scen"><thead><tr><th>场景</th><th>测的是什么</th><th>传统路径（半双工）</th>'
            '<th>GPT-Live（原生全双工）</th><th>先听这两段</th></tr></thead><tbody>' + ''.join(rows) + '</tbody></table></div>')

def focus(case):
    v = SCEN[case]
    note = ('<div><b>注意</b>' + E(v['note']) + '</div>') if v.get('note') else ''
    return (f"<div class=\"focus\"><div><b>测什么</b>{E(v['q'])}</div><div><b>传统路径</b>{E(v['half'])}</div>"
            f"<div><b>GPT-Live</b>{E(v['full'])}</div>{note}<div><b>先听</b>{listen_links(v['ls'])}</div></div>")


def section(case, title, desc, variants):
    cards = []
    for sysn, ins in variants:
        for rep in (1, 2, 3):
            cards.append(card(f'{sysn}_{case}_{ins}_r{rep}'))
    return f'<h3 id="{case}">{E(title)}</h3><p class="desc">{E(desc)}</p>{focus(case)}<div class="grid">{"".join(cards)}</div>'

body = []
body.append(f'''<p class="back"><a href="{ART}Voice-Live%E7%B3%BB%E5%88%9719%EF%BC%9A%E9%99%84%E5%92%8C%E4%B8%8E%E5%8E%9F%E7%94%9F%E5%85%A8%E5%8F%8C%E5%B7%A5.md#73-%E6%B5%8B%E8%AF%95%E5%9C%BA%E6%99%AF">← Voice Live 系列 19：附和与原生全双工</a></p>
<h1>Semantic VAD 判停与原生全双工：中文对照录音</h1>
<p class="lede">同一段中文，分别交给 Voice Live 传统的 Realtime 协议（gpt-realtime-2.1 配中文 Semantic VAD 和 EOU 判停，半双工轮次）和 GPT-Live-1.2（原生全双工），听两边在候选人讲述时出不出声、在哪儿出声，以及 AI 讲话时被插话怎么处理。15 组用例，每组 3 次，共 45 段录音。</p>
<div class="warn"><b>怎么听：</b>戴耳机。每段都是双声道，<b>左声道是用户</b>（Azure TTS 合成的普通话），<b>右声道是 AI</b>，按客户端实际播放的时间线还原。时间线里蓝色是用户、橙色是 AI；▼ 是传统路径开了一轮回答，× 是这一轮被取消，竖短线是判停，长虚线是插话注入点；时间线超出范围时右端标“…”。</div>
<nav class="toc"><a href="#scen">六个场景</a><a href="#d1">候选人在说</a><a href="#u_cont">连续</a><a href="#u_breath">换气 0.4 秒</a><a href="#u_pause">停 2 秒</a><a href="#d2">AI 在说</a><a href="#i_en">“嗯”</a><a href="#i_wait">“嗯，等一下”</a><a href="#i_slow">“慢一点”</a><a href="#method">做法</a></nav>
<h2>看到了什么</h2>
<ul class="find">
<li><b>GPT-Live 默认就会附和。</b>指令里没提，它也在候选人讲述中途出“嗯”“嗯，你说”；换气只有 0.4 秒时基本都和候选人重叠。加上附和策略后次数变多，停顿够长时多落在停顿里。默认指令下还会在停顿里催“还有呢？”。</li>
<li><b>传统路径从不在讲述中途出声，它在停顿处出的是一整轮回答。</b>停 0.4 秒时那一轮 0.6 秒内被取消、听不出来；停 2 秒时每次停顿都开口说起一整轮回答，说了半句就被候选人接着讲打断，它要说的内容有“请继续”，也有“我先记录到这里”这样的收尾。</li>
<li><b>插话时差别最直观。</b>传统路径先停下、再开一轮重讲；GPT-Live 不停，在说的过程中接住插话、改后面的话。两边都按要求放慢了，用户的“嗯”两边都不会把 AI 打断。</li>
<li><b>结束语：</b>传统路径 9 次都带了评价（违反“不要评价”），GPT-Live 18 次都没有，但有一次自己说了“我们下一题”。</li>
</ul>''')
body.append(scen_table())
body.append('<h2 id="d1">候选人在说</h2><p class="desc">面试官指令：候选人完整答完后，用一两句话简短回应并致谢，不要评价对错，不要追问。“加附和策略”在此之外要求讲述中用很短的中文倾听声表示在听，可以短暂重叠，不接管话轮。</p>')
for c, t, ds in D1:
    body.append(section(c, t, ds, [('rt', 'default'), ('live', 'default'), ('live', 'bc')]))
body.append('<h2 id="d2">AI 在说</h2><p class="desc">讲师指令：用户提问后用中文详细讲解，用户插话时按用户的意思调整。插话在 AI 开口 3 秒后注入。</p>')
for c, t, ds in D2:
    body.append(section(c, t, ds, [('rt', 'default'), ('live', 'default')]))
clips = ''.join(f'<figure><figcaption>{E(n)}</figcaption><audio controls preload="none" src="{REL}clip_{k}.m4a"></audio></figure>' for k, n in CLIPS)
body.append(f'''<h2 id="method">做法</h2>
<ul class="find">
<li><b>传统路径：</b>Voice Live Realtime 协议，gpt-realtime-2.1；turn_detection 为 azure_semantic_vad_multilingual（中文，remove_filler_words 开，音频型 EOU，silence_duration_ms 500），create_response、interrupt_response、auto_truncate 都开。客户端收到 speech_started 就停止播放，丢弃这一轮之后到达的音频。</li>
<li><b>GPT-Live 路径：</b>Voice Live 的 GPT-Live 路径，自带部署 gpt-live-1.2，委派后台配 gpt-6-sol（本测试用不到）。</li>
<li><b>用户声音：</b>Azure TTS 普通话男声合成，经 WebSocket 每 100 毫秒按实时节奏推送；没有扬声器回声。</li>
<li><b>判定：</b>双方是否在说话按音量切分；“短”指 1.5 秒以内。语速两边算法不同，只适合各自比较插话前后。</li>
<li><b>边界：</b>合成语音、无回声、每组 3 次、一个资源上跑了一天；传统路径用的 Semantic VAD 是不是已经是 v2，文档没说。</li>
</ul>
<h3>输入素材</h3><div class="inputs">{clips}</div>''')

page = f'''<!doctype html><html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>Semantic VAD 判停与原生全双工：中文对照录音</title>
<link rel="stylesheet" href="style.css"></head><body><main>
{''.join(body)}
<footer>2026-12-22 实测 · 音频托管在 GitHub Release · 由 build.py 从本地实验记录生成</footer>
</main></body></html>'''
open(os.path.join(HERE, 'index.html'), 'w').write(page)
print('index.html', len(page) // 1024, 'KB')
