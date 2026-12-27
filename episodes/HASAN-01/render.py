import concurrent.futures, json, os, subprocess, sys
from pathlib import Path
os.chdir(Path(__file__).resolve().parent)
Path('renders/cache').mkdir(parents=True,exist_ok=True)
os.environ['XDG_CACHE_HOME']=str(Path('renders/cache').resolve())
fps=30
output=Path(sys.argv[1] if len(sys.argv)>1 else 'Mahadesh-Alak-HASAN-01-Review.mp4').resolve()
voice=Path(sys.argv[2] if len(sys.argv)>2 else 'voice.wav').resolve()
shots=json.load(open('shots.json'))
for a in shots:
 if a['file']=='chamber.jpg':
  a.update(file='chamber-pd.jpg',archive=True)
  a.pop('credit',None)
 if a['file']=='courtyard.jpg':
  a.update(file='courtyard-pd.jpg',archive=True,x=.51,y=.5)
  a.pop('credit',None)
def probe(p,*args):
 return subprocess.check_output(['ffprobe','-v','error',*args,str(p)],text=True).strip()
duration=float(probe(voice,'-show_entries','format=duration','-of','csv=p=0'))
assert abs(duration-shots[-1]['to'])<.12
def ts(t,fmt='ass'):
 n=round(t*(100 if fmt=='ass' else 1000));base=(100 if fmt=='ass' else 1000);q,f=divmod(n,base);m,s=divmod(q,60);h,m=divmod(m,60)
 return f'{h}:{m:02d}:{s:02d}.{f:02d}' if fmt=='ass' else f'{h:02d}:{m:02d}:{s:02d},{f:03d}'
header="""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
ScaledBorderAndShadow: yes
WrapStyle: 2
YCbCr Matrix: TV.709
[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding
Style: Cap,Noto Sans Arabic,64,&H00FFFFFF,&H000000FF,&H0012100E,&H6012100E,-1,0,0,0,100,100,0,0,1,7,1,2,94,94,605,1
Style: Pop,Noto Sans Arabic,66,&H006267F0,&H000000FF,&H0012100E,&H6012100E,-1,0,0,0,100,100,0,0,1,7,1,2,94,94,605,1
Style: Label,Noto Sans Arabic,37,&H00EEE9E4,&H000000FF,&H00211915,&H80211915,-1,0,0,0,100,100,0,0,1,3,0,8,90,90,248,1
Style: Source,Noto Sans Arabic,30,&H00ECE9E7,&H000000FF,&H0017100A,&H9017100A,-1,0,0,0,100,100,0,0,1,3,0,9,66,112,188,1
Style: Brand,Noto Sans Arabic,27,&H00E7DECE,&H000000FF,&H0017100A,&H9017100A,-1,0,0,0,100,100,0,0,1,3,0,7,70,60,188,1
[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
"""
events=[]; srt=[]
def event(start,end,st,line,z=0):
 events.append(f'Dialogue: {z},{ts(start)},{ts(end)},{st},,0,0,0,,{line}')
event(0,duration,'Brand','محدش قالك')
for i,row in enumerate(Path('captions.tsv').read_text().splitlines(),1):
 start,end,line=row.split('\t')
 start,end=float(start),float(end)
 event(start,end,'Pop' if line in {'مش هو!','فضل لغز'} else 'Cap',line+('\u200f' if line[-1] in '؟!' else ''),2)
 srt.append(f'{i}\n{ts(start,"srt")} --> {ts(end,"srt")}\n{line}')
Path('HASAN-01-captions.srt').write_text('\n\n'.join(srt)+'\n')
timeline=[]; t0=0
for a in shots:
 t1=a['to']
 if a.get('tag'): event(t0,min(t1,t0+2.64),'Label',a['tag'],1)
 if a.get('ai'): event(t0,t1,'Source','إعادة تخيّل بالذكاء الاصطناعي',1)
 if a.get('archive'): event(t0,t1,'Source','رسم معماري من القرن التاسع عشر',1)
 timeline.append((t0,t1,a));t0=t1
Path('HASAN-01-captions.ass').write_text(header+'\n'.join(events)+'\n')
def run(args):
 subprocess.run(['ffmpeg','-hide_banner','-nostdin','-loglevel','error','-y',*args],check=True)
def render(item):
 i,(t0,t1,a)=item
 p=Path('visuals')/a['file'];w,h=map(int,probe(p,'-select_streams','v:0','-show_entries','stream=width,height','-of','csv=p=0:s=x').split('x'))
 h=h//2*2;f0=round(t0*fps);n=round(t1*fps)-f0;x=a.get('x',.5);y=a.get('y',.5);steps=[]
 if 'panel' in a:
  ww=w//3;left=round(a['panel']*w/3);steps.append(f'crop={ww-4}:{h}:{left+2}:0');w=ww-4
 if w/h>=9/16: cw,ch=int(h*9/16)//2*2,h
 else: cw,ch=w//2*2,int(w*16/9)//2*2
 xx=2*round(min(max(x*w-cw/2,0),w-cw)/2);yy=2*round(min(max(y*h-ch/2,0),h-ch)/2)
 steps.append(f'crop={cw}:{ch}:{xx}:{yy}')
 if a.get('archive'): steps.append('eq=brightness=-0.10:contrast=1.12:saturation=0.78')
 elif not a.get('ai'): steps.append('eq=brightness=-0.075:contrast=1.11:saturation=0.77')
 z0=a.get('initial',1.01); dz=a.get('zoom',.055)
 steps+=['scale=1280:2276:flags=bicubic',f"zoompan=z='{z0}+{dz}*on/{max(1,n-1)}':x='(iw-iw/zoom)/2':y='(ih-ih/zoom)/2':d={n}:s=1080x1920:fps=30",'setsar=1',f'setpts=PTS+{f0}/30/TB','ass=HASAN-01-captions.ass','setpts=PTS-STARTPTS','format=yuv420p']
 out=Path('renders')/f'{i:02d}.mp4'
 run(['-filter_threads','1','-threads','1','-i',str(p),'-vf',','.join(steps),'-frames:v',str(n),'-an','-c:v','libx264','-threads','2','-preset','veryfast','-crf','21','-g','60','-keyint_min','60','-sc_threshold','0','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-video_track_timescale','30000',str(out)])
 print(f'shot {i+1}/{len(timeline)} rendered',flush=True)
 return out
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
 parts=list(pool.map(render,enumerate(timeline)))
Path('cuts.txt').write_text(''.join(f"file '{p}'\nduration {(round(t1*fps)-round(t0*fps))/fps:.9f}\n" for p,(t0,t1,a) in zip(parts,timeline)))
run(['-f','concat','-safe','0','-i','cuts.txt','-i',str(voice),'-map','0:v:0','-map','1:a:0','-c:v','copy','-c:a','aac','-b:a','160k','-ar','48000','-movflags','+faststart',str(output)])
print(probe(output,'-show_entries','format=duration,size:stream=codec_name,width,height,avg_frame_rate,sample_rate,channels','-of','compact'),flush=True)
