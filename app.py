import streamlit as st
import cv2
from ultralytics import YOLO
import numpy as np
import time

# Page Config
st.set_page_config(
    page_title="VisionAI | Object Detection",
    page_icon="🤖",
    layout="wide"
)

# Load External CSS
def local_css(file_name):
    with open(file_name) as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# Main App
def main():
    try:
        local_css("VisionAI/style.css")
    except:
        pass

    st.markdown('<h1 class="glow-text">VisionAI <span class="accent-text">Dashboard</span></h1>', unsafe_allow_html=True)
    st.markdown('<p class="subtitle">Detecção de objetos em tempo real impulsionada por YOLOv8</p>', unsafe_allow_html=True)

    # Sidebar
    st.sidebar.markdown('<h2 class="sidebar-title">Configurações</h2>', unsafe_allow_html=True)
    model_type = st.sidebar.selectbox("Modelo", ["YOLOv8n (Rápido)", "YOLOv8s (Equilibrado)"])
    conf_threshold = st.sidebar.slider("Confiança Mínima", 0.0, 1.0, 0.45)
    
    # Load Model
    @st.cache_resource
    def load_model(name):
        model_name = "yolov8n.pt" if "n" in name else "yolov8s.pt"
        return YOLO(model_name)

    model = load_model(model_type)

    # Layout
    col1, col2 = st.columns([2, 1])

    with col1:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        run_camera = st.checkbox("🔥 Ligar Câmera", value=False)
        frame_placeholder = st.empty()
        st.markdown('</div>', unsafe_allow_html=True)

    with col2:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown('<h3 class="card-title">Estatísticas em Tempo Real</h3>', unsafe_allow_html=True)
        stats_placeholder = st.empty()
        st.markdown('</div>', unsafe_allow_html=True)

    if run_camera:
        vid = cv2.VideoCapture(0)
        
        while vid.isOpened() and run_camera:
            ret, frame = vid.read()
            if not ret:
                st.error("Erro ao acessar a câmera.")
                break

            # Process Frame
            results = model(frame, conf=conf_threshold, verbose=False)
            
            # Annotated Frame
            annotated_frame = results[0].plot()
            
            # Get detections count
            classes = results[0].boxes.cls.tolist()
            names = results[0].names
            counts = {}
            for cls_id in classes:
                name = names[int(cls_id)]
                counts[name] = counts.get(name, 0) + 1

            # Update Streamlit
            frame_placeholder.image(cv2.cvtColor(annotated_frame, cv2.COLOR_BGR2RGB), channels="RGB")
            
            # Update Stats
            stats_html = "<ul>"
            for obj, count in counts.items():
                stats_html += f"<li><strong>{obj}:</strong> {count}</li>"
            stats_html += "</ul>"
            stats_placeholder.markdown(stats_html, unsafe_allow_html=True)

            if not run_camera:
                break
        
        vid.release()

if __name__ == "__main__":
    main()
