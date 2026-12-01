
import os
import sys
import time
from io import BytesIO

import streamlit as st
from PIL import Image
=====================================================

BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

sys.path.insert(0, BASE_DIR)
from src.pipeline import process_image


st.set_page_config(
    page_title="SmartBlur | AI Image Protection",
    page_icon="🔒",
    layout="wide",
    initial_sidebar_state="collapsed"
)
st.markdown("""
<style>

.stApp {
    background:
        radial-gradient(circle at 15% 5%, rgba(49, 80, 170, 0.17), transparent 30%),
        radial-gradient(circle at 90% 30%, rgba(111, 55, 170, 0.13), transparent 30%),
        #090d18;
    color: #f1f5f9;
}

.block-container {
    max-width: 1250px;
    padding-top: 2rem;
    padding-bottom: 4rem;
}

.hero {
    background: linear-gradient(
        120deg,
        rgba(22, 35, 68, 0.95),
        rgba(27, 24, 55, 0.95)
    );
    border: 1px solid rgba(129, 155, 255, 0.22);
    border-radius: 24px;
    padding: 38px 42px;
    margin-bottom: 30px;
    position: relative;
    overflow: hidden;
}

.hero:after {
    content: "";
    position: absolute;
    width: 250px;
    height: 250px;
    right: -70px;
    top: -100px;
    background: rgba(91, 123, 255, 0.16);
    filter: blur(60px);
    border-radius: 50%;
}

.hero-content {
    position: relative;
    z-index: 1;
}

.logo {
    font-size: 15px;
    font-weight: 800;
    letter-spacing: 3px;
    color: #91aaff;
    margin-bottom: 15px;
}

.hero-title {
    font-size: 48px;
    font-weight: 850;
    letter-spacing: -2px;
    color: #ffffff;
    margin: 0;
}

.hero-title span {
    color: #8ba5ff;
}

.hero-subtitle {
    color: #aab6d0;
    font-size: 17px;
    margin-top: 12px;
    max-width: 650px;
    line-height: 1.6;
}

.status {
    display: inline-block;
    background: rgba(51, 211, 153, 0.12);
    color: #55e5ae;
    border: 1px solid rgba(51, 211, 153, 0.3);
    border-radius: 30px;
    padding: 7px 13px;
    font-size: 12px;
    font-weight: 700;
    margin-bottom: 15px;
}

.section-title {
    color: #f1f5f9;
    font-size: 23px;
    font-weight: 750;
    margin-top: 32px;
    margin-bottom: 8px;
}

.section-description {
    color: #8793aa;
    font-size: 14px;
    margin-bottom: 20px;
}

div[data-testid="stVerticalBlockBorderWrapper"] {
    background: rgba(19, 27, 44, 0.85);
    border: 1px solid rgba(132, 153, 190, 0.15);
    border-radius: 18px;
}

div[data-testid="stFileUploader"] {
    background: rgba(19, 27, 44, 0.75);
    border: 1px dashed rgba(126, 151, 255, 0.5);
    border-radius: 18px;
    padding: 18px;
}

div[data-testid="stFileUploader"] label {
    color: #e4eaff !important;
}

.stButton > button {
    width: 100%;
    border: none;
    border-radius: 12px;
    padding: 14px 20px;
    min-height: 50px;
    background: linear-gradient(100deg, #5278f5, #8159e8);
    color: white;
    font-weight: 750;
    font-size: 15px;
    transition: all 0.2s ease;
}

.stButton > button:hover {
    transform: translateY(-2px);
    box-shadow: 0 8px 25px rgba(90, 110, 255, 0.28);
    border: none;
    color: white;
}

.stDownloadButton > button {
    width: 100%;
    border-radius: 12px;
    min-height: 48px;
    background: rgba(76, 110, 245, 0.15);
    border: 1px solid rgba(110, 145, 255, 0.5);
    color: #cbd8ff;
    font-weight: 700;
}

.stDownloadButton > button:hover {
    background: rgba(76, 110, 245, 0.3);
    color: white;
    border-color: #819bff;
}

.metric-card {
    background: linear-gradient(
        145deg,
        rgba(25, 37, 64, 0.95),
        rgba(19, 27, 44, 0.95)
    );
    border: 1px solid rgba(132, 153, 190, 0.17);
    border-radius: 18px;
    padding: 24px;
    min-height: 125px;
}

.metric-label {
    color: #a5b1c9;
    font-size: 14px;
    font-weight: 600;
}

.metric-number {
    font-size: 38px;
    font-weight: 850;
    color: #ffffff;
    margin-top: 9px;
}

.metric-icon {
    font-size: 23px;
    margin-bottom: 10px;
}

.image-label {
    color: #dce5ff;
    font-weight: 750;
    font-size: 16px;
    margin-bottom: 10px;
}

.info-strip {
    background: rgba(53, 78, 145, 0.12);
    border: 1px solid rgba(110, 140, 240, 0.2);
    border-radius: 14px;
    padding: 15px 18px;
    color: #b6c6ec;
    font-size: 13px;
    line-height: 1.6;
    margin-top: 20px;
}

.footer {
    text-align: center;
    color: #64718a;
    font-size: 12px;
    margin-top: 55px;
    padding-top: 22px;
    border-top: 1px solid rgba(132, 153, 190, 0.13);
}

h1, h2, h3, p {
    color: #f1f5f9;
}

[data-testid="stImage"] img {
    border-radius: 14px;
}

.stAlert {
    border-radius: 12px;
}

#MainMenu {
    visibility: hidden;
}

footer {
    visibility: hidden;
}

header {
    background: transparent !important;
}

</style>
""", unsafe_allow_html=True)
st.markdown("""
<div class="hero">
    <div class="hero-content">
        <div class="logo">SMARTBLUR / AI TECHNOLOGY</div>
        <div class="status">● RENDSZER ONLINE</div>
        <h1 class="hero-title">
            Your privacy.<br>
            <span>Our intelligence.</span>
        </h1>
        <div class="hero-subtitle">
            Intelligens képanonimizálás mesterséges intelligenciával.
            Az arcok és a rendszámok automatikus felismerése és elmosása
            egyetlen lépésben.
        </div>
    </div>
</div>
""", unsafe_allow_html=True)


st.markdown('<div class="section-title">Beállítások</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="section-description">'
    'Állítsd be, mit anonimizáljon a SmartBlur, és milyen erősen alkalmazza az elmosást.'
    '</div>',
    unsafe_allow_html=True
)

with st.expander("⚙️ Anonimizálási beállítások megnyitása", expanded=True):
    settings_col1, settings_col2 = st.columns(2)
    with settings_col1:
        blur_faces_setting = st.checkbox(
            "Arcok anonimizálása", value=True, key="setting_blur_faces"
        )
        blur_plates_setting = st.checkbox(
            "Rendszámok anonimizálása", value=True, key="setting_blur_plates"
        )
    with settings_col2:
        blur_strength_setting = st.slider(
            "Elmosás erőssége", min_value=11, max_value=71,
            value=51, step=4, key="setting_blur_strength",
            help="Nagyobb érték erősebb elmosást eredményez."
        )
        plate_confidence_setting = st.slider(
            "Rendszámfelismerés érzékenysége",
            min_value=0.10, max_value=0.80, value=0.25, step=0.05,
            key="setting_plate_confidence",
            help="Alacsonyabb érték több találatot, de több téves felismerést is eredményezhet."
        )

st.caption(
    "A beállítások a kép- és videófeldolgozásra egyaránt érvényesek."
)

st.markdown(
    '<div class="section-title">01 / Kép anonimizálása</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-description">'
    'Válaszd ki az anonimizálni kívánt képet a számítógépedről.'
    '</div>',
    unsafe_allow_html=True
)

uploaded_file = st.file_uploader(
    "Húzd ide a képet, vagy tallózz a fájlok között",
    type=["jpg", "jpeg", "png"],
    help="Támogatott formátumok: JPG, JPEG, PNG"
)
if uploaded_file is None:

    for key in [
        "result",
        "diagnostic",
        "face_count",
        "plate_count",
        "image_processing_seconds",
        "file_id"
    ]:
        st.session_state.pop(key, None)

    st.markdown(
        """
        <div class="info-strip">
            💡 <b>Hogyan működik?</b><br>
            1. Tölts fel egy képet.<br>
            2. Indítsd el az AI-alapú feldolgozást.<br>
            3. A SmartBlur felismeri az arcokat és rendszámokat.<br>
            4. Töltsd le az anonimizált képet.
        </div>
        """,
        unsafe_allow_html=True
    )

else:

    current_file_id = (
        uploaded_file.name,
        uploaded_file.size
    )

    if st.session_state.get("file_id") != current_file_id:

        for key in [
            "result",
            "diagnostic",
            "face_count",
            "plate_count",
            "image_processing_seconds"
        ]:
            st.session_state.pop(key, None)

        st.session_state["file_id"] = current_file_id

    original_image = Image.open(uploaded_file).convert("RGB")

    st.markdown(
        '<div class="section-title">Kép feldolgozása</div>',
        unsafe_allow_html=True
    )

    with st.container(border=True):

        col1, col2 = st.columns([1.5, 1])

        with col1:

            st.markdown("**Kiválasztott kép**")

            st.image(
                original_image,
                use_container_width=True
            )

        with col2:

            st.markdown("**Kép információk**")

            st.markdown(
                f"""
                <div class="metric-card">
                    <div class="metric-label">FÁJLNÉV</div>
                    <div style="
                        font-size: 15px;
                        font-weight: 700;
                        color: #ffffff;
                        margin-top: 12px;
                        overflow-wrap: anywhere;
                        line-height: 1.5;
                    ">
                        {uploaded_file.name}
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )

            st.markdown(
                f"""
                <div class="metric-card">
                    <div class="metric-label">KÉPMÉRET</div>
                    <div style="font-size:22px;font-weight:800;margin-top:8px;">
                        {original_image.width} × {original_image.height}
                    </div>
                    <br>
                    <div class="metric-label">FORMÁTUM</div>
                    <div style="font-size:17px;font-weight:700;margin-top:8px;">
                        {uploaded_file.type or "Kép"}
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )

            st.write("")

            process_button = st.button(
                "🔒  Kép anonimizálása",
                use_container_width=True
            )
    if process_button:

        try:

            with st.spinner(
                "A mesterséges intelligencia elemzi a képet..."
            ):

                images_dir = os.path.join(
                    BASE_DIR,
                    "images"
                )

                os.makedirs(
                    images_dir,
                    exist_ok=True
                )

                temp_path = os.path.join(
                    images_dir,
                    "uploaded_image.jpg"
                )

                original_image.save(
                    temp_path,
                    format="JPEG"
                )

                image_start_time = time.perf_counter()
                result = process_image(
                    temp_path,
                    blur_strength=blur_strength_setting,
                    blur_faces=blur_faces_setting,
                    blur_plates=blur_plates_setting,
                    plate_confidence=plate_confidence_setting
                )
                image_processing_seconds = time.perf_counter() - image_start_time

                st.session_state["image_processing_seconds"] = image_processing_seconds
                st.session_state["result"] = result["anonymized"]
                st.session_state["diagnostic"] = result["diagnostic"]
                st.session_state["face_count"] = result["face_count"]
                st.session_state["plate_count"] = result["plate_count"]

            st.success(
                "A kép anonimizálása sikeresen befejeződött!"
            )

        except Exception as error:

            st.error(
                f"Hiba történt a feldolgozás során: {error}"
            )
    if "result" in st.session_state:

        st.markdown("---")

        st.markdown(
            '<div class="section-title">Felismerési eredmények</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            '<div class="section-description">'
            'A mesterséges intelligencia által felismert objektumok száma.'
            '</div>',
            unsafe_allow_html=True
        )

        metric_col1, metric_col2 = st.columns(2)

        with metric_col1:

            st.markdown(
                f"""
                <div class="metric-card">
                    <div class="metric-icon">👤</div>
                    <div class="metric-label">FELISMERT ARCOK</div>
                    <div class="metric-number">
                        {st.session_state["face_count"]}
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )

        with metric_col2:

            st.markdown(
                f"""
                <div class="metric-card">
                    <div class="metric-icon">🚘</div>
                    <div class="metric-label">FELISMERT RENDSZÁMOK</div>
                    <div class="metric-number">
                        {st.session_state["plate_count"]}
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )
        st.markdown(
            '<div class="section-title">Feldolgozási statisztikák</div>',
            unsafe_allow_html=True
        )

        stats_col1, stats_col2, stats_col3 = st.columns(3)
        stats_col1.metric("Felismert arcok", st.session_state["face_count"])
        stats_col2.metric("Felismert rendszámok", st.session_state["plate_count"])
        stats_col3.metric(
            "Feldolgozási idő",
            f'{st.session_state.get("image_processing_seconds", 0):.2f} mp'
        )

        st.caption(
            f'Aktív beállítások: elmosás {blur_strength_setting}, '
            f'arcok {"bekapcsolva" if blur_faces_setting else "kikapcsolva"}, '
            f'rendszámok {"bekapcsolva" if blur_plates_setting else "kikapcsolva"}, '
            f'rendszám confidence {plate_confidence_setting:.2f}.'
        )

        st.markdown(
            '<div class="section-title">Képek összehasonlítása</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            '<div class="section-description">'
            'Hasonlítsd össze az eredeti és az anonimizált képet.'
            '</div>',
            unsafe_allow_html=True
        )

        original_col, result_col = st.columns(2)

        with original_col:

            st.markdown(
                '<div class="image-label">Eredeti kép</div>',
                unsafe_allow_html=True
            )

            st.image(
                original_image,
                use_container_width=True
            )

        with result_col:

            st.markdown(
                '<div class="image-label">Anonimizált kép</div>',
                unsafe_allow_html=True
            )

            st.image(
                st.session_state["result"],
                use_container_width=True
            )

        st.markdown("---")

        st.markdown(
            '<div class="section-title">Eredmény letöltése</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            '<div class="section-description">'
            'Töltsd le az elkészült, anonimizált képet.'
            '</div>',
            unsafe_allow_html=True
        )

        output_buffer = BytesIO()

        result_image = Image.fromarray(
            st.session_state["result"]
        )

        result_image.save(
            output_buffer,
            format="JPEG",
            quality=95
        )

        st.download_button(
            label="⬇  Anonimizált kép letöltése",
            data=output_buffer.getvalue(),
            file_name="smartblur_anonymized.jpg",
            mime="image/jpeg",
            use_container_width=True
        )

        st.markdown(
            """
            <div class="info-strip">
                🔐 <b>Adatvédelem:</b>
                A rendszer automatikusan felismeri és elhomályosítja
                a képen található arcokat és rendszámokat.
                A felismerés nem garantálja minden érzékeny részlet
                megtalálását, ezért fontos a végeredmény ellenőrzése.
            </div>
            """,
            unsafe_allow_html=True
        )
==========================================

st.markdown("---")
st.markdown('<div class="section-title">02 / Videó anonimizálása</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="section-description">Tölts fel egy videót: a ByteTrack követi a személyeket és autókat, a SmartBlur pedig elhomályosítja a felismert arcokat és rendszámokat.</div>',
    unsafe_allow_html=True
)
uploaded_video = st.file_uploader(
    "Videó feltöltése", type=["mp4", "mov", "avi", "mkv"],
    help="Támogatott formátumok: MP4, MOV, AVI, MKV", key="smartblur_video_uploader"
)

if uploaded_video is None:
    st.session_state.pop("video_result_path", None)
    st.session_state.pop("video_file_id", None)
else:
    current_video_id=(uploaded_video.name,uploaded_video.size)
    if st.session_state.get("video_file_id") != current_video_id:
        st.session_state.pop("video_result_path",None)
        st.session_state.pop("video_stats",None)
        st.session_state["video_file_id"]=current_video_id
    video_bytes=uploaded_video.getvalue()
    st.markdown("**Eredeti videó előnézete**")
    st.video(video_bytes, width=650)
    st.caption(f"Fájlnév: {uploaded_video.name} · Méret: {uploaded_video.size/(1024*1024):.1f} MB")
    if st.button("🎬 Videó anonimizálása objektumkövetéssel",use_container_width=True,key="process_smartblur_video"):
        import tempfile
        from src.video_pipeline import process_video
        temp_input=None
        temp_output=None
        try:
            suffix=os.path.splitext(uploaded_video.name)[1] or ".mp4"
            with tempfile.NamedTemporaryFile(suffix=suffix,delete=False) as f:
                f.write(video_bytes)
                temp_input=f.name
            output_file=tempfile.NamedTemporaryFile(suffix="_smartblur.mp4",delete=False)
            temp_output=output_file.name
            output_file.close()
            progress=st.progress(0,text="Videó feldolgozása...")
            def update_progress(value):
                progress.progress(value,text=f"Videó feldolgozása: {value*100:.0f}%")
            video_start_time = time.perf_counter()
            with st.spinner("A videó feldolgozása folyamatban van..."):
                stats=process_video(
                    temp_input,
                    temp_output,
                    progress_callback=update_progress,
                    blur_strength=blur_strength_setting,
                    blur_faces=blur_faces_setting,
                    blur_plates=blur_plates_setting,
                    plate_confidence=plate_confidence_setting
                )
            stats["processing_seconds"] = time.perf_counter() - video_start_time
            stats["processing_fps"] = (
                stats["frame_count"] / stats["processing_seconds"]
                if stats["processing_seconds"] > 0 else 0
            )
            st.session_state["video_result_path"]=temp_output
            st.session_state["video_stats"]=stats
            st.success("A videó anonimizálása elkészült!")
        except Exception as error:
            if temp_output and os.path.exists(temp_output): os.remove(temp_output)
            st.error(f"Hiba történt a videó feldolgozásakor: {error}")
        finally:
            if temp_input and os.path.exists(temp_input): os.remove(temp_input)

    result_path=st.session_state.get("video_result_path")
    if result_path and os.path.exists(result_path):
        stats=st.session_state.get("video_stats",{})
        with open(result_path,"rb") as f: processed_bytes=f.read()
        st.markdown("**Anonimizált videó előnézete**")
        st.video(processed_bytes, format="video/mp4", width=650)
        st.markdown("**Videófeldolgozási statisztikák**")
        c1,c2,c3=st.columns(3)
        c1.metric("Feldolgozott képkockák",stats.get("frame_count",0))
        c2.metric("Arcészlelések",stats.get("face_detections",0))
        c3.metric("Rendszámészlelések",stats.get("plate_detections",0))
        c4,c5,c6=st.columns(3)
        c4.metric("Feldolgozási idő",f'{stats.get("processing_seconds",0):.2f} mp')
        c5.metric("Átlagos feldolgozási sebesség",f'{stats.get("processing_fps",0):.1f} FPS')
        c6.metric("Videó képkockasebessége",f'{stats.get("fps",0):.1f} FPS')
        st.caption(
            f'Felbontás: {stats.get("width",0)} × {stats.get("height",0)} · '
            f'Elmosás: {blur_strength_setting} · '
            f'Arcok: {"be" if blur_faces_setting else "ki"} · '
            f'Rendszámok: {"be" if blur_plates_setting else "ki"} · '
            f'Confidence: {plate_confidence_setting:.2f}'
        )
        st.download_button(
            "⬇ Anonimizált videó letöltése",data=processed_bytes,
            file_name="smartblur_anonymized.mp4",mime="video/mp4",
            use_container_width=True,key="download_smartblur_video"
        )
        st.info("A ByteTrack a személyeket és autókat követi. Az arc- és rendszámkeresés az egyes képkockákon történik. Gyors mozgás, kitakarás vagy rossz képminőség esetén előfordulhat kihagyott felismerés, ezért ellenőrizd a kész videót.")

st.markdown(
    """
    <div class="footer">
        <b>SMARTBLUR</b> &nbsp;|&nbsp;
        AI-POWERED IMAGE ANONYMIZATION
        <br><br>
        Intelligent detection. Automated privacy protection.
    </div>
    """,
    unsafe_allow_html=True
)
