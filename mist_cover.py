from manim import*
import numpy as np,os,shutil,subprocess,sys,tempfile
from pathlib import Path
config.frame_width=20
config.frame_height=20
config.background_color=BLACK
W="#FFFFFF"
R=ManimColor("#E63946")
Y=ManimColor("#FFD23F")
C=10.0
def P(x,y):return np.array([x-C,y-C,0.0])
def path():
	p=[(14,11),(12,13),(8,15),(7,15),(7,16),(9,17),(5,17),(6,16),(6,15),(4,15)]
	p+=[(4+np.cos(a),14+np.sin(a)) for a in np.linspace(np.pi/2,3*np.pi/2,97)[1:-1]]
	p+=[(4,13),(6,13),(6,9),(4,9),(3,8),(4,7),(6,7),(6,6),(7,5),(7,7),(8,7),(12,9),(14,11)]
	return [P(x,y) for x,y in p]
def hole():return [P(x,y) for x,y in [(12,11),(8,13),(7,13),(7,9),(8,9),(12,11)]]
def grad():return [interpolate_color(R,WHITE,t*6) if t<=1/6 else interpolate_color(WHITE,Y,(t-5/6)*6) if t>5/6 else WHITE for t in np.linspace(0,1,121)]
class Cover(Scene):
	def construct(self):
		self.camera.background_color=BLACK
		e=Polygon(*path(),color=W,fill_color=W,fill_opacity=1,stroke_opacity=0,stroke_width=0)
		e.set_sheen_direction(UP).set_fill(color=grad(),opacity=1)
		h=Polygon(*hole(),color=BLACK,fill_color=BLACK,fill_opacity=1,stroke_opacity=0,stroke_width=0)
		g=VGroup(*[Text(c,font="Microsoft YaHei",weight=BOLD,font_size=242,color=W) for c in "延济联禁"])
		for c,y in zip(g,(16,12,8,4)):c.stretch_to_fit_width(4).stretch_to_fit_height(4).move_to(P(17,y))
		f=MathTex(r"\mathrm{Yoki}\hspace{1.671em}\cdot\hspace{1.671em}\mathrm{Ranki}",color=W).scale_to_fit_height(1).stretch_to_fit_width(12).move_to(P(8,1.5))
		self.add(e,h,g,f)
		print("COVER",[[round(float(c.width),3),round(float(c.height),3)] for c in g],[round(float(f.width),3),round(float(f.height),3)],[round(float(e.width),3),round(float(e.height),3)])
def main():
	q=Path(__file__).resolve().parent
	while True:
		raw=input("封面边长 n（默认 3840）：").strip()
		if not raw:n=3840;break
		try:n=int(raw)
		except ValueError:print("请输入正整数。");continue
		if n<=0:print("请输入正整数。");continue
		break
	out=q/f"cover-{n}.png"
	media=Path(tempfile.mkdtemp(prefix=".render-",dir=str(q)))
	cmd=[sys.executable,"-m","manim","-s","-v","WARNING","-r",f"{n},{n}","--media_dir",str(media),"--disable_caching",str(q/"mist_cover.py"),"Cover"]
	try:
		print(f"正在用 Manim 生成 {n}×{n} 封面…",flush=True)
		res=subprocess.run(cmd,cwd=str(q))
		if res.returncode:raise SystemExit(res.returncode)
		fs=sorted(media.rglob("Cover*.png"),key=lambda p:p.stat().st_mtime,reverse=True)
		if not fs:raise RuntimeError("没有找到 Manim 的输出帧")
		shutil.copyfile(fs[0],out)
		print(f"已生成：{out}")
	finally:shutil.rmtree(media,ignore_errors=True)
if __name__=="__main__":main()
