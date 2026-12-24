"""python3 kit/rendu.py episodes/<dossier> planche [t1 t2 ...]  -> planche.png (moments clés) + contrôle des débordements
   python3 kit/rendu.py episodes/<dossier> film                   -> <dossier>.mp4 (1080x1920, 30 i/s, musique)"""
import sys,os,json,subprocess,shutil
from playwright.sync_api import sync_playwright
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from musique import musique
d=os.path.abspath(sys.argv[1]);cfg=json.load(open(d+'/film.json'));D=cfg.get('duree',30.0);cta=cfg.get('cta',21.25);nom=os.path.basename(d)
chrome=next((c for c in(shutil.which('google-chrome'),shutil.which('chromium')) if c),None)
JS="""()=>{const r=[];document.querySelectorAll('.a,.bt,.w,svg text').forEach(e=>{if(e.tagName=='svg')return;const b=e.getBoundingClientRect();if(b.width<2||getComputedStyle(e).visibility=='hidden'||!e.textContent.trim())return;if(b.right>962||b.left<40||b.bottom>1530)r.push(e.textContent.trim().slice(0,40)+' droite='+Math.round(b.right)+' bas='+Math.round(b.bottom))});return r}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox','--allow-file-access-from-files'],**({'executable_path':chrome} if chrome else {}));g=b.new_page(viewport={'width':1080,'height':1920});err=[]
    g.on('pageerror',lambda e:err.append(str(e)));g.goto('file://'+d+'/film.html');g.wait_for_function('window.pret',timeout=15000);g.wait_for_timeout(300)
    if sys.argv[2]=='planche':
        import cv2,numpy as np
        ts=[float(x) for x in sys.argv[3:]] or [1.6,4,6.5,9,11.5,14,16.5,20.5,23.7,29];o=[]
        for t in ts:
            g.evaluate(f'seek({t})');g.screenshot(path='/tmp/t.png');o.append(cv2.resize(cv2.imread('/tmp/t.png'),(405,720),interpolation=cv2.INTER_AREA))
            for x in g.evaluate(JS):print('DÉBORDE t=%s :'%t,x)
        while len(o)%2:o.append(np.full_like(o[0],255))
        n=len(o)//2;cv2.imwrite(d+'/planche.png',np.vstack([np.hstack(o[:n]),np.hstack(o[n:])]))
    else:
        f=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-c:v','mjpeg','-framerate','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-crf','17','-preset','veryfast','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','/tmp/tmp_image.mp4'],stdin=subprocess.PIPE)
        for i in range(int(30*D)):g.evaluate(f'seek({i/30})');f.stdin.write(g.screenshot(type='jpeg',quality=92))
        f.stdin.close();assert f.wait()==0
        musique('/tmp/son.wav',cfg['musique'],D,cta)
        subprocess.run(['ffmpeg','-y','-loglevel','error','-i','/tmp/tmp_image.mp4','-i','/tmp/son.wav','-af','loudnorm=I=-14:TP=-1.5','-ar','48000','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart',f'{d}/{nom}.mp4'],check=True)
        print(subprocess.run(['ffprobe','-v','error','-show_entries','stream=codec_name,width,height,nb_frames,duration','-of','csv',f'{d}/{nom}.mp4'],capture_output=True,text=True).stdout)
    b.close();print('ERREURS PAGE :',err or 'aucune')
