#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""build.py — يقرأ offer.json ويبني script.json + project.json + الصوت.
   python3 build.py            # كل شي (الصوت يُعاد بس لو تغيّر النص)
   python3 build.py --no-voice # بدون صوت (تعديل ألوان/حقول بس)
"""
import json, os, sys, subprocess, hashlib, wave, re
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
PIPER_MODEL = os.environ.get('PIPER_MODEL', '/tmp/claude-0/s/933991960514/scratchpad/tts/ar_JO-kareem-medium.onnx')
SR = 48000


def sh(cmd, **kw):
    r = subprocess.run(cmd, capture_output=True, **kw)
    if r.returncode: raise RuntimeError(r.stderr.decode('utf-8', 'replace')[-600:])
    return r.stdout


def make_script(o):
    return [
        {'id': 'l1', 'text': o['hook'], 'gap_after': 0.35},
        {'id': 'l2', 'text': o['teaser'], 'gap_after': 0.45},
        {'id': 'l3', 'text': f"{o['priceSpoken']} {o['unit']} {o['per']}.", 'gap_after': 0.5},
        {'id': 'l4', 'text': f"تكفي ل{o['capacity']}.", 'gap_after': 0.45},
        {'id': 'l5', 'text': o['featuresSpoken'], 'gap_after': 0.5},
        {'id': 'l6', 'text': o['hotel'] + '.', 'gap_after': 1.3},
        {'id': 'l8', 'text': o['ctaSpoken'], 'gap_after': 0.3},
    ]


def make_project(o, script):
    return {
        'name': 'عرض ' + o['hotel'], 'fps': 60, 'width': 1080, 'height': 1920, 'bpm': 120, 'beatsPerBar': 4, 'beatOffset': 0,
        'palette': {'bg': '#1F2449', 'ink': '#FFFFFF', 'acc': '#2884FF', 'clay': '#1C6FE0', 'hi': '#7FB4FF', 'mut': '#A9B1D6'},
        'fonts': {'display': 'Cairo', 'body': 'Cairo', 'num': 'Cairo'},
        'extraFonts': [{'family': 'Cairo', 'file': 'assets/Cairo-900.ttf', 'weight': '900'}],
        'images': {'logoDark': 'assets/logo-vertical-on-dark.png', 'logoColor': 'assets/logo-vertical-color.png', 'icon': 'assets/icon-on-dark.png'},
        'post': {'grain': 0.0, 'vignette': 0.0},
        'offer': o,
        'timing': {'snap': 'none', 'leadIn': 0.3, 'gap': 0.2, 'startPad': 0.25, 'tail': 0.9},
        'scenes': [
            {'id': 's1', 'file': 'scenes/s1.js', 'lines': ['l1'], 'minDur': 3.0},
            {'id': 's2', 'file': 'scenes/s2.js', 'lines': ['l2'], 'minDur': 2.2, 'transition': {'type': 'wipe', 'dur': 0.32, 'dir': 'ltr', 'bar': 60, 'color': '#2884FF', 'ease': 'expoInOut'}},
            {'id': 's3', 'file': 'scenes/s3.js', 'lines': ['l3'], 'minDur': 3.4, 'transition': {'type': 'flash', 'dur': 0.2}},
            {'id': 's4', 'file': 'scenes/s4.js', 'lines': ['l4'], 'minDur': 2.8, 'transition': {'type': 'push', 'dur': 0.34, 'dir': 'up', 'ease': 'expoInOut'}},
            {'id': 's5', 'file': 'scenes/s5.js', 'lines': ['l5'], 'minDur': 4.4, 'transition': {'type': 'wipe', 'dur': 0.32, 'dir': 'rtl', 'bar': 60, 'color': '#2884FF', 'ease': 'expoInOut'}},
            {'id': 's6', 'file': 'scenes/s6.js', 'lines': ['l6'], 'minDur': 3.4, 'transition': {'type': 'iris', 'dur': 0.4, 'at': [540, 900], 'ease': 'expoInOut'}},
            {'id': 's7', 'file': 'scenes/s7.js', 'lines': ['l8'], 'minDur': 5.2, 'transition': {'type': 'crossfade', 'dur': 0.4}},
        ],
    }


def piper_line(text, out48):
    tmp = out48 + '.raw.wav'
    subprocess.run(['python3', '-m', 'piper', '-m', PIPER_MODEL, '-f', tmp, '--length-scale', '0.9', '--sentence-silence', '0.0', '--', text], check=True, capture_output=True)
    raw = sh(['ffmpeg', '-v', 'error', '-i', tmp, '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'])
    os.remove(tmp)
    x = np.frombuffer(raw, dtype=np.float32).copy()
    win = int(.01 * SR); n = len(x) // win
    rms = 20 * np.log10(np.sqrt((x[:n * win].reshape(n, win) ** 2).mean(1)) + 1e-9)
    on = np.where(rms > -42)[0]
    a = max(0, on[0] * win - int(.03 * SR)); b = min(len(x), (on[-1] + 1) * win + int(.08 * SR))
    x = x[a:b]; f = int(.005 * SR); x[:f] *= np.linspace(0, 1, f); x[-f:] *= np.linspace(1, 0, f)
    x = x / max(1e-6, np.abs(x).max()) * 0.89
    with wave.open(out48, 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype('<i2').tobytes())
    return x


def word_times(text, x):
    """توزيع توقيت الكلمات على الصوت بحسب عدد الحروف + وقفة صغيرة عند الفاصلة/السؤال"""
    words = [w for w in re.split(r'\s+', text.strip()) if w]
    wt = []
    for w in words:
        n = len(re.sub(r'[^\w]', '', w)) + 1.2
        if re.search(r'[،,؟?.]$', w): n += 1.4
        wt.append(n)
    # حدود الكلام الفعلي (بعد تقليص الصمت) — الصوت كله كلام
    dur = len(x) / SR; tot = sum(wt); t = 0.0; out = []
    for w, k in zip(words, wt):
        d = dur * k / tot; out.append({'w': w, 's': round(t, 3), 'e': round(t + d * 0.92, 3)}); t += d
    return out


def main():
    o = json.load(open(os.path.join(HERE, 'offer.json'), encoding='utf-8'))
    script = make_script(o)
    json.dump(script, open(os.path.join(HERE, 'script.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    json.dump(make_project(o, script), open(os.path.join(HERE, 'project.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    nP = len(o['priceSpoken'].split())
    sfx = [{'type': 'whoosh', 'at': 'scene:s2-0.1'}, {'type': 'whoosh', 'at': 'scene:s3-0.05'}, {'type': 'whoosh', 'at': 'scene:s4-0.1'},
           {'type': 'whoosh', 'at': 'scene:s5-0.1'}, {'type': 'swoosh-pass', 'at': 'scene:s6-0.1'}, {'type': 'shimmer', 'at': 'line-end:l6+0.2', 'gain': 0.8},
           {'type': 'pop', 'at': 'scene:s7+0.2'}]
    sfx += [{'type': 'tick', 'at': f'scene:s2+{0.4 + i * 0.11:.2f}', 'gain': 0.6} for i in range(10)]
    sfx += [{'type': 'tick', 'at': f'word:l3:0+{i * 0.1:.2f}', 'gain': 0.5} for i in range(5)]
    sfx.append({'type': 'impact', 'at': f'word:l3:{nP}-0.05'})
    sfx += [{'type': 'pop', 'at': f'word:l4:1+{0.12 + i * 0.14:.2f}', 'gain': 0.7} for i in range(o['capacityCount'])]
    json.dump(sfx, open(os.path.join(HERE, 'sfx.json'), 'w', encoding='utf-8'), indent=1)
    if '--no-voice' in sys.argv: return
    VO = os.path.join(HERE, 'vo'); os.makedirs(VO, exist_ok=True)
    wj = os.path.join(VO, 'words.json'); old = {}
    if os.path.exists(wj): old = {L['id']: L for L in json.load(open(wj, encoding='utf-8'))['lines']}
    lines = []
    for L in script:
        key = hashlib.sha1((L['text'] + PIPER_MODEL.split('/')[-1]).encode()).hexdigest()[:10]
        f = os.path.join(VO, L['id'] + '.wav')
        if L['id'] in old and old[L['id']].get('hash') == key and os.path.exists(f):
            e = old[L['id']]; e['gap_after'] = L['gap_after']; lines.append(e); print('= ', L['id'], '(cache)'); continue
        x = piper_line(L['text'], f)
        lines.append({'id': L['id'], 'text': L['text'], 'file': 'vo/' + L['id'] + '.wav', 'dur': round(len(x) / SR, 4),
                      'words': word_times(L['text'], x), 'gap_after': L['gap_after'], 'source': 'piper', 'hash': key})
        print('+ ', L['id'], round(len(x) / SR, 2), 's')
    json.dump({'voice': 'piper:ar_JO-kareem-medium', 'source': 'tts', 'lines': lines}, open(wj, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
