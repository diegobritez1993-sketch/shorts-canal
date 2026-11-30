import json, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
IN = '/mnt/user-data/uploads/Record_2026-11-25-12-12-29.mkv'
clips = json.load(open('clips.json'))
def job(a):
    i, (s, e, k, sp) = a
    d = e - s; od = d / sp
    talk_i = sum(1 for c in clips[:i] if c[2] == 'talk')
    crop = 'crop=960:720:160:0'
    if k == 'talk' and talk_i % 2 == 1 and od > 1.2: crop = 'crop=816:612:232:54'   # punch-in ~1.18x
    vf = f'{crop},scale=1280:960:flags=bicubic,setpts=(PTS-STARTPTS)/{sp},fps=30,format=yuv420p'
    cmd = ['ffmpeg', '-v', 'error', '-y', '-ss', f'{s:.3f}', '-t', f'{d:.3f}', '-i', IN]
    if k == 'talk':
        cmd += ['-vf', vf, '-af', f'asetpts=PTS-STARTPTS,atempo={sp},aresample=48000', '-ac', '2']
    else:
        cmd += ['-f', 'lavfi', '-t', f'{od:.3f}', '-i', 'anullsrc=r=48000:cl=stereo', '-map', '0:v', '-map', '1:a', '-vf', vf]
    cmd += ['-t', f'{od:.3f}', '-c:v', 'libx264', '-preset', 'ultrafast', '-crf', '18', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', f'clips/{i:04d}.mp4']
    r = subprocess.run(cmd, capture_output=True, text=True)
    return i, r.returncode, r.stderr[-300:]
with ThreadPoolExecutor(3) as ex:
    for i, rc, err in ex.map(job, list(enumerate(clips))):
        if rc: print('ERR', i, err)
open('list.txt', 'w').write(''.join(f"file 'clips/{i:04d}.mp4'\n" for i in range(len(clips))))
print('done')
