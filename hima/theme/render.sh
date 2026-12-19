set -e
endcut(){ # in T endpng out
  in=$1; T=$2; png=$3; out=$4
  D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $in)
  L=$(python3 -c "print(round($D-$T,3))"); A=$(python3 -c "print(round($T+0.4,3))")
  ffmpeg -v error -y -i $in -loop 1 -framerate 30 -t $L -i $png -i bug.png -filter_complex \
   "[0:v]trim=0:$A,setpts=PTS-STARTPTS,fps=30,settb=1/30,format=yuv420p,setsar=1[a];[1:v]scale=1080:1920,fps=30,settb=1/30,format=yuv420p,setsar=1[b];[a][b]xfade=transition=fade:duration=0.4:offset=$T[v0];[v0][2:v]overlay=40:230:enable='lt(t,$T)'[v]" \
   -map "[v]" -map 0:a? -c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p -c:a aac -b:a 160k -t $D out/tmp.mp4
  mv out/tmp.mp4 $out
}
endcut reel1.mp4 12.3 end_reel1.png out/hima_reel1.mp4
endcut reel2.mp4 12.3 end_reel2.png out/hima_reel2.mp4
endcut reel3.mp4 12.3 end_reel3.png out/hima_reel3.mp4
endcut reel4.mp4 16.1 end_reel4.png out/hima_reel4.mp4
endcut reel5.mp4 17.5 end_reel5.png out/hima_reel5.mp4
endcut lostkey_sfx.mp4 15.4 end_lostkey.png out/hima_lostkey.mp4
python3 - <<'PY'
import json,subprocess,os
t=json.load(open('cardtimes.json'))
for f,(a,d,_,_) in t.items():
    s=max(0,a-0.5)
    subprocess.run(['ffmpeg','-v','error','-y','-i',f,'-loop','1','-framerate','30','-i','card.png','-i','bug.png','-filter_complex',
      f"[1:v]format=rgba,fade=in:st={s:.3f}:d=0.3:alpha=1[c];[0:v][c]overlay=60:400:shortest=1[v1];[v1][2:v]overlay=40:230[v]",
      '-map','[v]','-map','0:a?','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-c:a','copy','out/tmp.mp4'],check=True)
    os.rename('out/tmp.mp4','out/hima_'+f)
PY
