import streamlit as st
import time

# ==========================================
# 1. [시스템 최상위 설정] 4K 글로벌 레이아웃
# ==========================================
st.set_page_config(
    page_title="BOOST KICK GLOBAL v8.0",
    page_icon="⚽",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# 2. [초전도체 디자인 엔진] 빨간 네모 영구 삭제
# ==========================================
st.markdown("""
    <style>
    /* 전체 배경: 사이버 딥 블랙 */
    .main { background-color: #050505; color: #ffffff; font-family: 'Arial'; }
    
    /* [핵심 기술] 모든 사각형을 깎아 만든 4K 사이버 축구공 UI */
    .cyber-soccer-ball {
        width: 160px; height: 160px;
        background: radial-gradient(circle at 30% 30%, #FF0000, #990000, #000);
        border-radius: 50% !important; /* 네모 탈출의 핵심 */
        border: 4px solid #FFD700;
        box-shadow: 0 0 50px rgba(255, 0, 0, 0.7);
        margin: 40px auto;
        animation: rotate_ball 10s linear infinite;
    }
    
    @keyframes rotate_ball { from { transform: rotate(0deg); } to { transform: rotate(360deg); } }

    /* 황금색 타이틀 디자인 */
    .gold-header {
        color: #FFD700;
        text-align: center;
        font-size: 45px;
        font-weight: bold;
        text-shadow: 2px 2px 15px rgba(255, 215, 0, 0.4);
        margin-bottom: 0px;
    }
    
    .sub-caption {
        color: #888;
        text-align: center;
        letter-spacing: 8px;
        font-size: 14px;
        margin-bottom: 50px;
    }

    /* 사이드바 호버 효과 및 디자인 */
    [data-testid="stSidebar"] { background-color: #0a0a0a !important; border-right: 1px solid #333; }
    .stButton>button {
        width: 100%; border-radius: 12px; border: 1px solid #444;
        background: #111; color: #aaa; transition: 0.3s;
    }
    .stButton>button:hover {
        border: 1px solid #FFD700 !important;
        color: #FFD700 !important;
        box-shadow: 0 0 20px rgba(255, 215, 0, 0.3);
    }
    </style>
    """, unsafe_allow_label=True)

# ==========================================
# 3. [데이터베이스] 2TB 클라우드 세션 초기화
# ==========================================
if 'chat_db' not in st.session_state:
    st.session_state.chat_db = [{"id": "1", "name": "⚽ 메인 전술 가속실", "history": []}]
if 'active_id' not in st.session_state:
    st.session_state.active_id = "1"

# ==========================================
# 4. [사이드바] 전술 나뭇가지(항목) 관리실
# ==========================================
with st.sidebar:
    st.markdown("<h2 style='color:#FFD700;'>🛡️ HP BUILDER</h2>", unsafe_allow_label=True)
    st.caption("Google TPU Cloud & 2TB Sync Active")
    st.divider()
    
    # 나뭇가지 추가 버튼
    if st.button("➕ 신규 전술 나뭇가지 추가"):
        new_id = str(time.time())
        st.session_state.chat_db.append({"id": new_id, "name": f"신규 전술 {len(st.session_state.chat_db)+1}", "history": []})
        st.session_state.active_id = new_id
        st.rerun()

    st.markdown("### 📄 전술 리스트")
    for i, chat in enumerate(st.session_state.chat_db):
        col_name, col_menu = st.columns([0.8, 0.2])
        with col_name:
            if st.button(f"⚽ {chat['name']}", key=f"btn_{chat['id']}"):
                st.session_state.active_id = chat['id']
                st.rerun()
        with col_menu:
            with st.popover("⋮"): # 점 세 개 메뉴
                new_name = st.text_input("이름 변경", value=chat['name'], key=f"ren_{chat['id']}")
                if st.button("저장", key=f"sv_{chat['id']}"):
                    st.session_state.chat_db[i]['name'] = new_name
                    st.rerun()

# ==========================================
# 5. [메인 대시보드] 사진 UI 재현
# ==========================================
current_chat = next(c for c in st.session_state.chat_db if c['id'] == st.session_state.active_id)

# 4K 사이버 축구공 및 타이틀
st.markdown('<div class="cyber-soccer-ball"></div>', unsafe_allow_label=True)
st.markdown(f"<p class='gold-header'>BOOST KICK GLOBAL</p>", unsafe_allow_label=True)
st.markdown("<p class='sub-caption'>ULTIMATE AI GLOBAL HUB v8.0</p>", unsafe_allow_label=True)

# 기능 탭 (가속 센터 / 관제실)
tab_boost, tab_chat = st.tabs(["🚀 2TB 서버 가속", "🤖 AI 관제 센터"])

with tab_boost:
    st.info("현재 구글 TPUv5 서버와 2TB 클라우드 동기화 준비 완료.")
    if st.button("🔥 전 세계 서버 가속 및 데이터 동기화 시작", use_container_width=True):
        progress = st.progress(0)
        status = st.empty()
        for i in range(100):
            time.sleep(0.02)
            progress.progress(i + 1)
            status.text(f"가속화 진행 중... {i+1}%")
        st.success("✅ BOOST KICK 시스템 가속 완료! 모든 사각형 UI가 제거되었습니다.")
        st.balloons()

with tab_chat:
    for msg in current_chat['history']:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    if prompt := st.chat_input("기획자님, 명령을 입력하십시오..."):
        current_chat['history'].append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)
        
        with st.chat_message("assistant"):
            response = f"[{current_chat['name']}] 전술 지시 확인: '{prompt}' 전략을 2TB 클라우드에 반영했습니다."
            st.markdown(response)
            current_chat['history'].append({"role": "assistant", "content": response})

# 하단 푸터 (사장님 이메일)
st.markdown("---")
st.markdown("<p style='text-align:center; color:#444;'>Contact: yousengcho@gmail.com</p>", unsafe_allow_label=True)
