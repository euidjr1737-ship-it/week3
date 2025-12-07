import streamlit as st
import random
import math
import numpy as np
import matplotlib.pyplot as plt

def random_palette(k=5):
    """
    Returns a list of k random pastel-like colors as (R, G, B) tuples.
    """
    return [(random.uniform(0.7, 1.0), random.uniform(0.7, 1.0), random.uniform(0.7, 1.0)) for _ in range(k)]

def blob(center=(0.5, 0.5), r=0.3, points=200, wobble=0.15):
    """
    Generates coordinates for a wobbly, organic blob shape.
    """
    angles = np.linspace(0, 2 * math.pi, points)
    radii = r * (1 + wobble * (np.random.rand(points) - 0.5))
    x = center[0] + radii * np.cos(angles)
    y = center[1] + radii * np.sin(angles)
    return x, y

def draw_poster(n_layers=8, palette_size=6, figsize=(7, 10)):
    """
    The main function to draw the generative abstract poster.
    """
    fig, ax = plt.subplots(figsize=figsize)
    ax.axis('off')
    ax.set_facecolor((0.98, 0.98, 0.97))
    
    palette = random_palette(palette_size)
    
    for _ in range(n_layers):
        cx, cy = random.random(), random.random()
        rr = random.uniform(0.15, 0.45)
        x, y = blob(center=(cx, cy), r=rr, wobble=random.uniform(0.05, 0.25))
        color = random.choice(palette)
        alpha = random.uniform(0.25, 0.6)
        ax.fill(x, y, color=color, alpha=alpha, edgecolor='none')
    
    ax.text(0.05, 0.95, "Generative Abstract Art", fontsize=18, weight='bold', transform=ax.transAxes)
    ax.text(0.05, 0.91, "Matplotlib & Python", fontsize=11, transform=ax.transAxes)
    
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    
    return fig

# Streamlit 앱 UI
st.set_page_config(page_title="Generative Art", page_icon="🎨", layout="wide")

st.title("🎨 생성형 추상 아트 생성기")
st.markdown("매번 새로운 추상 아트를 생성합니다!")

# 사이드바에 컨트롤 추가
st.sidebar.header("설정")
n_layers = st.sidebar.slider("레이어 수", min_value=3, max_value=20, value=10, step=1)
palette_size = st.sidebar.slider("팔레트 크기", min_value=3, max_value=10, value=6, step=1)
seed = st.sidebar.number_input("시드 값 (같은 값 = 같은 결과)", min_value=0, value=random.randint(0, 10000))

# 새로운 아트 생성 버튼
col1, col2, col3 = st.columns([1, 1, 1])
with col2:
    if st.button("🎲 새 아트 생성", use_container_width=True):
        seed = random.randint(0, 10000)
        st.sidebar.number_input("시드 값 (같은 값 = 같은 결과)", min_value=0, value=seed, key="new_seed")

# 시드 설정 및 아트 생성
random.seed(seed)
np.random.seed(seed)

with st.spinner("아트를 생성하는 중..."):
    fig = draw_poster(n_layers=n_layers, palette_size=palette_size)
    st.pyplot(fig)

# 다운로드 기능 (선택사항)
st.sidebar.markdown("---")
st.sidebar.info("💡 왼쪽 슬라이더로 레이어 수와 팔레트 크기를 조정하세요!")
st.sidebar.markdown("시드 값을 기록하면 같은 아트를 다시 생성할 수 있습니다.")
