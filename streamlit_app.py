# streamlit, matplotlib을 이용한 1차 함수 그래프 그리기 앱

import streamlit as st
import matplotlib.pyplot as plt
import numpy as np
import os
import matplotlib.font_manager as fm

# fonts 폴더에서 첫 번째 폰트 파일을 찾아 한글 폰트로 설정
def set_korean_font():
	fonts_dir = os.path.join(os.path.dirname(__file__), 'fonts')
	try:
		font_files = [f for f in os.listdir(fonts_dir) if f.lower().endswith('.ttf') or f.lower().endswith('.otf')]
		if font_files:
			font_path = os.path.join(fonts_dir, font_files[0])
			fm.fontManager.addfont(font_path)
			font_name = fm.FontProperties(fname=font_path).get_name()
			plt.rc('font', family=font_name)
			plt.rcParams['axes.unicode_minus'] = False
			return font_name
		else:
			return None
	except Exception as e:
		return None

font_name = set_korean_font()
if font_name:
	st.info(f"한글 폰트가 적용되었습니다: {font_name}")
else:
	st.warning("한글 폰트 적용에 실패했습니다. 기본 폰트가 사용됩니다.")

st.set_page_config(page_title="1차 함수 그래프 그리기", layout="centered")
st.title("1차 함수 그래프 그리기")

mode = st.radio("입력 방식을 선택하세요", ("기울기와 y절편", "좌표평면 두 점"))

if mode == "기울기와 y절편":
	m = st.number_input("기울기(m)", value=1.0, format="%f")
	b = st.number_input("y절편(b)", value=0.0, format="%f")
	if st.button("그래프 그리기", key="draw1"):
		x = np.linspace(-10, 10, 400)
		y = m * x + b
		fig, ax = plt.subplots(figsize=(6, 6))
		ax.plot(x, y, label=f"y = {m:.2f}x + {b:.2f}", color="blue")
		# x축, y축 두껍게
		ax.axhline(0, color="black", linewidth=2)
		ax.axvline(0, color="black", linewidth=2)
		ax.set_xlabel("x")
		ax.set_ylabel("y")
		ax.grid(True, which='both', linestyle='--', linewidth=0.5)
		ax.legend()
		ax.set_xlim(-10, 10)
		ax.set_ylim(-10, 10)
		st.pyplot(fig)

elif mode == "좌표평면 두 점":
	x1 = st.number_input("첫 번째 점의 x좌표", value=-1.0, format="%f")
	y1 = st.number_input("첫 번째 점의 y좌표", value=0.0, format="%f")
	x2 = st.number_input("두 번째 점의 x좌표", value=1.0, format="%f")
	y2 = st.number_input("두 번째 점의 y좌표", value=2.0, format="%f")
	if st.button("그래프 그리기", key="draw2"):
		if x1 == x2:
			st.error("x좌표가 같은 경우 1차 함수가 아닙니다.")
		else:
			m = (y2 - y1) / (x2 - x1)
			b = y1 - m * x1
			x = np.linspace(-10, 10, 400)
			y = m * x + b
			fig, ax = plt.subplots(figsize=(6, 6))
			ax.plot(x, y, label=f"y = {m:.2f}x + {b:.2f}", color="green")
			ax.scatter([x1, x2], [y1, y2], color="red", zorder=5, label="입력한 두 점")
			# x축, y축 두껍게
			ax.axhline(0, color="black", linewidth=2)
			ax.axvline(0, color="black", linewidth=2)
			ax.set_xlabel("x")
			ax.set_ylabel("y")
			ax.grid(True, which='both', linestyle='--', linewidth=0.5)
			ax.legend()
			ax.set_xlim(-10, 10)
			ax.set_ylim(-10, 10)
			st.pyplot(fig)
