import streamlit as st
import pandas as pd
from datetime import datetime
import os

# Pre-imports used across tabs
from collections import Counter

# -----------------------------------------
# Page Config
# -----------------------------------------
st.set_page_config(
    page_title="DataSense — Unstructured Data Explorer",
    page_icon="🎬",
    layout="wide"
)

# -----------------------------------------
# Custom Clean Dark Theme CSS
# -----------------------------------------
st.markdown("""
<style>
/* General layout */
.main {
    background-color: #0e1117;
    color: #e6edf3;
    font-family: "Inter", sans-serif;
    padding: 1.5rem 2rem;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: rgba(18, 21, 27, 0.95);
    backdrop-filter: blur(10px);
    border-right: 1px solid #30363d;
}

/* Headings */
h1, h2, h3 {
    color: #f0f6fc;
    font-weight: 600;
}
h1 {
    margin-bottom: 1rem;
}
h2, h3 {
    color: #c9d1d9;
}

/* Metrics */
div[data-testid="stMetricValue"] {
    color: #58a6ff;
    font-size: 1.7rem;
    font-weight: 700;
}
div[data-testid="stMetricLabel"] {
    color: #9da7b2;
}

/* Tabs */
.stTabs [data-baseweb="tab-list"] {
    background-color: rgba(22, 27, 34, 0.8);
    border-radius: 8px;
    padding: 0.4rem;
}
.stTabs [data-baseweb="tab"] {
    color: #8b949e;
    border-radius: 6px;
    transition: all 0.2s ease;
}
.stTabs [data-baseweb="tab"]:hover {
    background-color: rgba(88, 166, 255, 0.15);
    color: #58a6ff;
}
.stTabs [aria-selected="true"] {
    background-color: #161b22;
    color: #ffffff;
    font-weight: 600;
    border-bottom: none;
}

/* Buttons */
.stButton button, .stDownloadButton button {
    background: #1f6feb;
    color: white;
    border: none;
    border-radius: 6px;
    padding: 0.6rem 1.2rem;
    font-weight: 600;
}
.stButton button:hover, .stDownloadButton button:hover {
    background: #388bfd;
}

/* File uploader */
[data-testid="stFileUploader"] {
    background-color: rgba(22,27,34,0.6);
    border-radius: 8px;
    padding: 1rem;
}

/* Text area */
textarea {
    background-color: #161b22 !important;
    color: #e6edf3 !important;
    border: 1px solid #30363d !important;
    border-radius: 6px !important;
}

/* Info boxes */
.stAlert {
    background-color: rgba(56, 139, 253, 0.1);
    border: 1px solid #388bfd;
    border-radius: 6px;
    color: #e6edf3;
}

/* Cards */
.analysis-card {
    background: rgba(22,27,34,0.8);
    border-radius: 10px;
    padding: 1.5rem;
    border: 1px solid #30363d;
    margin-bottom: 1rem;
}

p, span, div, li {
    color: #e6edf3;
}
</style>
""", unsafe_allow_html=True)

# -----------------------------------------
# Header
# -----------------------------------------
st.title("🎬 DataSense — Unstructured Data Explorer")
st.caption("Analyze video, text, audio, and image data with advanced processing and insights.")

# -----------------------------------------
# Sidebar
# -----------------------------------------
with st.sidebar:
    st.header("📂 Data Type")
    data_type = st.radio(
        "Select analysis type:",
        ["🎥 Video Analysis", "📝 Text Analysis", "🎵 Audio Analysis", "🖼️ Image Analysis"]
    )
    st.markdown("---")
    st.caption("Upload your unstructured data for comprehensive analysis.")

# -----------------------------------------
# Video Analysis Section
# -----------------------------------------
if data_type == "🎥 Video Analysis":
    st.subheader("🎥 Video Analysis")
    
    # File uploader for video
    video_file = st.file_uploader(
        "Upload a video file",
        type=["mp4", "avi", "mov", "mkv", "webm"],
        help="Supported formats: MP4, AVI, MOV, MKV, WebM"
    )
    
    if video_file:
        # Save uploaded file temporarily
        with open("temp_video.mp4", "wb") as f:
            f.write(video_file.read())
        
        # Display video
        st.markdown("#### 🎬 Video Preview")
        st.video("temp_video.mp4")
        
        # Video metadata
        col1, col2, col3, col4 = st.columns(4)
        file_size = os.path.getsize("temp_video.mp4") / (1024 * 1024)  # MB
        col1.metric("File Size", f"{file_size:.2f} MB")
        col2.metric("Format", video_file.type.split('/')[-1].upper())
        col3.metric("File Name", video_file.name[:20] + "..." if len(video_file.name) > 20 else video_file.name)
        col4.metric("Upload Time", datetime.now().strftime("%H:%M:%S"))
        
        st.markdown("---")
        
        # Analysis options
        st.markdown("#### ⚙️ Analysis Options")
        analysis_tabs = st.tabs(["📊 Basic Info", "🎞️ Frame Analysis", "🔍 Object Detection", "📈 Advanced Metrics"])
        
        with analysis_tabs[0]:
            st.markdown("##### Basic Video Information")
            
            try:
                import cv2
                
                cap = cv2.VideoCapture("temp_video.mp4")
                fps = cap.get(cv2.CAP_PROP_FPS)
                frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
                width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
                height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
                duration = frame_count / fps if fps > 0 else 0
                cap.release()
                
                info_col1, info_col2, info_col3 = st.columns(3)
                info_col1.metric("Resolution", f"{width}x{height}")
                info_col2.metric("FPS", f"{fps:.2f}")
                info_col3.metric("Duration", f"{duration:.2f}s")
                
                info_col4, info_col5, info_col6 = st.columns(3)
                info_col4.metric("Total Frames", f"{frame_count:,}")
                info_col5.metric("Aspect Ratio", f"{width/height:.2f}:1")
                info_col6.metric("Bitrate", "Calculating...")
                
                # Video properties table
                st.markdown("##### 📋 Detailed Properties")
                properties_df = pd.DataFrame({
                    'Property': ['File Name', 'Format', 'Resolution', 'FPS', 'Duration', 'Total Frames', 'File Size'],
                    'Value': [
                        video_file.name,
                        video_file.type,
                        f"{width}x{height}",
                        f"{fps:.2f}",
                        f"{duration:.2f}s",
                        f"{frame_count:,}",
                        f"{file_size:.2f} MB"
                    ]
                })
                st.dataframe(properties_df, use_container_width=True, hide_index=True)
                
            except ImportError:
                st.warning("⚠️ OpenCV not installed. Install it with: `pip install opencv-python`")
                st.info("Basic file information only available.")
        
        with analysis_tabs[1]:
            st.markdown("##### 🎞️ Frame Extraction & Analysis")
            
            try:
                import cv2
                import numpy as np
                from PIL import Image
                
                cap = cv2.VideoCapture("temp_video.mp4")
                frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
                
                num_frames = st.slider("Number of frames to extract", 1, min(20, frame_count), 5)
                
                if st.button("🎬 Extract Frames", key="extract_frames"):
                    with st.spinner("Extracting frames..."):
                        frames = []
                        frame_indices = np.linspace(0, frame_count - 1, num_frames, dtype=int)
                        
                        for idx in frame_indices:
                            cap.set(cv2.CAP_PROP_POS_FRAMES, idx)
                            ret, frame = cap.read()
                            if ret:
                                frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                                frames.append(frame_rgb)
                        
                        cap.release()
                        
                        # Display extracted frames
                        st.markdown("##### Extracted Frames")
                        cols = st.columns(min(3, num_frames))
                        for i, frame in enumerate(frames):
                            with cols[i % 3]:
                                st.image(frame, caption=f"Frame {frame_indices[i]}", use_container_width=True)
                                
                                # Frame statistics
                                avg_color = frame.mean(axis=(0, 1))
                                st.caption(f"Avg RGB: ({avg_color[0]:.0f}, {avg_color[1]:.0f}, {avg_color[2]:.0f})")
                        
                        st.success(f"✅ Successfully extracted {len(frames)} frames!")
                
            except ImportError:
                st.warning("⚠️ OpenCV and PIL not installed. Install with: `pip install opencv-python pillow`")
        
        with analysis_tabs[2]:
            st.markdown("##### 🔍 Object Detection (Placeholder)")
            st.info("🚧 This feature requires advanced ML models (YOLO, etc.). Coming soon!")
            
            st.markdown("**Planned Features:**")
            st.markdown("""
            - 🎯 Object detection and counting
            - 👤 Face detection and recognition
            - 🚗 Vehicle detection
            - 🏷️ Scene classification
            - 📊 Confidence scores and bounding boxes
            """)
            
            # Simulated object detection
            if st.button("🔮 Simulate Detection", key="simulate_detection"):
                st.markdown("##### Detected Objects (Simulated)")
                simulated_objects = pd.DataFrame({
                    'Object': ['Person', 'Car', 'Tree', 'Building', 'Person'],
                    'Confidence': ['95%', '87%', '92%', '78%', '89%'],
                    'Frame': [45, 120, 230, 340, 450],
                    'Bounding Box': ['(120,80,200,300)', '(300,150,450,280)', '(50,30,150,280)', '(400,50,600,400)', '(180,90,250,320)']
                })
                st.dataframe(simulated_objects, use_container_width=True, hide_index=True)
        
        with analysis_tabs[3]:
            st.markdown("##### 📈 Advanced Video Metrics")
            
            try:
                import cv2
                import numpy as np
                import plotly.graph_objects as go
                
                cap = cv2.VideoCapture("temp_video.mp4")
                
                sample_frames = st.slider("Sample frames for analysis", 10, 100, 30)
                
                if st.button("📊 Analyze Video Metrics", key="analyze_metrics"):
                    with st.spinner("Analyzing video..."):
                        frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
                        frame_indices = np.linspace(0, frame_count - 1, sample_frames, dtype=int)
                        
                        brightness_values = []
                        contrast_values = []
                        
                        for idx in frame_indices:
                            cap.set(cv2.CAP_PROP_POS_FRAMES, idx)
                            ret, frame = cap.read()
                            if ret:
                                gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
                                brightness = np.mean(gray)
                                contrast = np.std(gray)
                                brightness_values.append(brightness)
                                contrast_values.append(contrast)
                        
                        cap.release()
                        
                        # Plot brightness over time
                        fig_brightness = go.Figure()
                        fig_brightness.add_trace(go.Scatter(
                            x=list(range(len(brightness_values))),
                            y=brightness_values,
                            mode='lines+markers',
                            name='Brightness',
                            line=dict(color='#58a6ff', width=2)
                        ))
                        fig_brightness.update_layout(
                            title='Brightness Variation Over Time',
                            xaxis_title='Sample Frame',
                            yaxis_title='Brightness (0-255)',
                            template='plotly_dark',
                            height=350
                        )
                        st.plotly_chart(fig_brightness, use_container_width=True)
                        
                        # Plot contrast over time
                        fig_contrast = go.Figure()
                        fig_contrast.add_trace(go.Scatter(
                            x=list(range(len(contrast_values))),
                            y=contrast_values,
                            mode='lines+markers',
                            name='Contrast',
                            line=dict(color='#39d353', width=2)
                        ))
                        fig_contrast.update_layout(
                            title='Contrast Variation Over Time',
                            xaxis_title='Sample Frame',
                            yaxis_title='Contrast (Std Dev)',
                            template='plotly_dark',
                            height=350
                        )
                        st.plotly_chart(fig_contrast, use_container_width=True)
                        
                        # Statistics
                        col1, col2, col3 = st.columns(3)
                        col1.metric("Avg Brightness", f"{np.mean(brightness_values):.2f}")
                        col2.metric("Avg Contrast", f"{np.mean(contrast_values):.2f}")
                        col3.metric("Stability Score", f"{100 - np.std(brightness_values):.1f}%")
                
            except ImportError:
                st.warning("⚠️ OpenCV not installed. Install it with: `pip install opencv-python`")
        
        # Cleanup
        st.markdown("---")
        if st.button("🗑️ Clear Video", key="clear_video"):
            if os.path.exists("temp_video.mp4"):
                os.remove("temp_video.mp4")
            st.rerun()
    
    else:
        st.info("👆 Upload a video file to begin analysis.")
        st.markdown("---")
        st.markdown("""
        **Video Analysis Features:**
        - 🎬 Video preview and playback
        - 📊 Metadata extraction (resolution, FPS, duration)
        - 🎞️ Frame extraction and analysis
        - 🔍 Object detection capabilities
        - 📈 Brightness and contrast analysis
        - 🎯 Scene detection and classification
        """)

# -----------------------------------------
# Text Analysis Section
# -----------------------------------------
elif data_type == "📝 Text Analysis":
    st.subheader("📝 Text Analysis")
    
    # Input method selection
    input_method = st.radio("Choose input method:", ["📄 Upload Text File", "✍️ Enter Text Manually"])
    
    text_content = None
    
    if input_method == "📄 Upload Text File":
        text_file = st.file_uploader(
            "Upload a text file",
            type=["txt", "md", "csv", "json", "log"],
            help="Supported formats: TXT, MD, CSV, JSON, LOG"
        )
        
        if text_file:
            text_content = text_file.read().decode('utf-8', errors='ignore')
            st.success(f"✅ Loaded {len(text_content)} characters from {text_file.name}")
    
    else:
        text_content = st.text_area(
            "Enter or paste your text here:",
            height=200,
            placeholder="Type or paste your text for analysis..."
        )
    
    if text_content:
        # Display text
        with st.expander("📖 View Full Text", expanded=False):
            st.text(text_content[:5000] + "..." if len(text_content) > 5000 else text_content)
        
        st.markdown("---")
        
        # Basic metrics
        st.markdown("#### 📊 Text Statistics")
        
        words = text_content.split()
        sentences = text_content.split('.')
        lines = text_content.split('\n')
        
        col1, col2, col3, col4, col5 = st.columns(5)
        col1.metric("Characters", f"{len(text_content):,}")
        col2.metric("Words", f"{len(words):,}")
        col3.metric("Sentences", f"{len(sentences):,}")
        col4.metric("Lines", f"{len(lines):,}")
        col5.metric("Avg Word Length", f"{sum(len(w) for w in words) / len(words):.1f}" if words else "0")
        
        st.markdown("---")
        
        # Analysis tabs
        analysis_tabs = st.tabs(["📈 Word Analysis", "🔤 Character Analysis", "💭 Sentiment", "🏷️ Keywords", "🔊 Text-to-Speech", "🎤 Speech-to-Text", "📚 Advanced NLP"])
        
        with analysis_tabs[0]:
            st.markdown("##### 📈 Word Frequency Analysis")
            
            # Word frequency
            import plotly.express as px
            
            # Clean and count words
            clean_words = [w.lower().strip('.,!?;:"()[]{}') for w in words if len(w) > 2]
            word_freq = Counter(clean_words)
            
            # Top words
            top_n = st.slider("Show top N words", 5, 50, 20, key="top_words")
            top_words = word_freq.most_common(top_n)
            
            if top_words:
                # Bar chart
                words_df = pd.DataFrame(top_words, columns=['Word', 'Frequency'])
                fig = px.bar(words_df, x='Word', y='Frequency',
                           title=f'Top {top_n} Most Frequent Words',
                           color='Frequency',
                           color_continuous_scale='Blues')
                fig.update_layout(template='plotly_dark', height=400)
                fig.update_xaxes(tickangle=-45)
                st.plotly_chart(fig, use_container_width=True)
                
                # Table
                st.dataframe(words_df, use_container_width=True, hide_index=True)
            
            # Word length distribution
            st.markdown("##### 📏 Word Length Distribution")
            word_lengths = [len(w) for w in words]
            length_dist = Counter(word_lengths)
            
            length_df = pd.DataFrame(sorted(length_dist.items()), columns=['Length', 'Count'])
            fig_length = px.bar(length_df, x='Length', y='Count',
                              title='Distribution of Word Lengths',
                              color='Count',
                              color_continuous_scale='Teal')
            fig_length.update_layout(template='plotly_dark', height=350)
            st.plotly_chart(fig_length, use_container_width=True)
        
        with analysis_tabs[1]:
            st.markdown("##### 🔤 Character Analysis")
            
            # Character frequency
            char_freq = Counter(text_content.lower())
            
            # Filter to letters only
            letters_only = {k: v for k, v in char_freq.items() if k.isalpha()}
            top_chars = sorted(letters_only.items(), key=lambda x: x[1], reverse=True)[:26]
            
            char_df = pd.DataFrame(top_chars, columns=['Character', 'Frequency'])
            
            import plotly.express as px
            fig_chars = px.bar(char_df, x='Character', y='Frequency',
                             title='Character Frequency Distribution',
                             color='Frequency',
                             color_continuous_scale='Viridis')
            fig_chars.update_layout(template='plotly_dark', height=400)
            st.plotly_chart(fig_chars, use_container_width=True)
            
            # Special characters
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("##### Letter Statistics")
                uppercase_count = sum(1 for c in text_content if c.isupper())
                lowercase_count = sum(1 for c in text_content if c.islower())
                
                stats_df = pd.DataFrame({
                    'Type': ['Uppercase', 'Lowercase', 'Digits', 'Spaces', 'Special Chars'],
                    'Count': [
                        uppercase_count,
                        lowercase_count,
                        sum(1 for c in text_content if c.isdigit()),
                        sum(1 for c in text_content if c.isspace()),
                        sum(1 for c in text_content if not c.isalnum() and not c.isspace())
                    ]
                })
                st.dataframe(stats_df, use_container_width=True, hide_index=True)
            
            with col2:
                st.markdown("##### Punctuation Frequency")
                punctuation = {k: v for k, v in char_freq.items() if k in '.,!?;:\'"()-'}
                if punctuation:
                    punct_df = pd.DataFrame(sorted(punctuation.items(), key=lambda x: x[1], reverse=True),
                                          columns=['Symbol', 'Count'])
                    st.dataframe(punct_df, use_container_width=True, hide_index=True)
                else:
                    st.info("No punctuation found")
        
        with analysis_tabs[2]:
            st.markdown("##### 💭 Sentiment Analysis")
            
            try:
                from textblob import TextBlob
                
                blob = TextBlob(text_content)
                sentiment = blob.sentiment
                
                # Sentiment metrics
                col1, col2, col3 = st.columns(3)
                
                polarity = sentiment.polarity
                subjectivity = sentiment.subjectivity
                
                # Determine sentiment
                if polarity > 0.1:
                    sentiment_label = "😊 Positive"
                    sentiment_color = "#39d353"
                elif polarity < -0.1:
                    sentiment_label = "😞 Negative"
                    sentiment_color = "#f85149"
                else:
                    sentiment_label = "😐 Neutral"
                    sentiment_color = "#58a6ff"
                
                col1.metric("Sentiment", sentiment_label)
                col2.metric("Polarity", f"{polarity:.3f}")
                col3.metric("Subjectivity", f"{subjectivity:.3f}")
                
                import plotly.graph_objects as go
                fig = go.Figure(go.Indicator(
                    mode="gauge+number+delta",
                    value=polarity,
                    domain={'x': [0, 1], 'y': [0, 1]},
                    title={'text': "Sentiment Polarity"},
                    delta={'reference': 0},
                    gauge={
                        'axis': {'range': [-1, 1]},
                        'bar': {'color': sentiment_color},
                        'steps': [
                            {'range': [-1, -0.3], 'color': "rgba(248, 81, 73, 0.3)"},
                            {'range': [-0.3, 0.3], 'color': "rgba(88, 166, 255, 0.3)"},
                            {'range': [0.3, 1], 'color': "rgba(57, 211, 83, 0.3)"}
                        ],
                        'threshold': {
                            'line': {'color': "white", 'width': 4},
                            'thickness': 0.75,
                            'value': polarity
                        }
                    }
                ))
                fig.update_layout(template='plotly_dark', height=300)
                st.plotly_chart(fig, use_container_width=True)
                
                st.markdown("##### 📖 Understanding the Metrics")
                st.markdown("""
                - **Polarity**: Ranges from -1 (most negative) to +1 (most positive)
                - **Subjectivity**: Ranges from 0 (very objective) to 1 (very subjective)
                """)
                
            except ImportError:
                st.warning("⚠️ TextBlob not installed. Install it with: `pip install textblob`")
                st.info("After installation, run: `python -m textblob.download_corpora`")
        
        with analysis_tabs[3]:
            st.markdown("##### 🏷️ Keyword Extraction")
            
            try:
                import re
                
                # Simple keyword extraction (remove common stop words)
                stop_words = {'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for',
                            'of', 'with', 'by', 'from', 'as', 'is', 'was', 'are', 'were', 'been',
                            'be', 'have', 'has', 'had', 'do', 'does', 'did', 'will', 'would',
                            'could', 'should', 'may', 'might', 'this', 'that', 'these', 'those',
                            'i', 'you', 'he', 'she', 'it', 'we', 'they', 'what', 'which', 'who',
                            'when', 'where', 'why', 'how', 'all', 'each', 'every', 'both', 'few',
                            'more', 'most', 'other', 'some', 'such', 'no', 'nor', 'not', 'only',
                            'own', 'same', 'so', 'than', 'too', 'very', 'can', 'just', 'now'}
                
                # Clean and filter words
                clean_words = [w.lower().strip('.,!?;:"()[]{}') for w in words 
                              if len(w) > 3 and w.lower() not in stop_words]
                
                keyword_freq = Counter(clean_words)
                top_keywords = keyword_freq.most_common(30)
                
                if top_keywords:
                    keywords_df = pd.DataFrame(top_keywords, columns=['Keyword', 'Frequency'])
                    
                    import plotly.express as px
                    fig = px.treemap(keywords_df.head(20), path=['Keyword'], values='Frequency',
                                   title='Top Keywords (Treemap)',
                                   color='Frequency',
                                   color_continuous_scale='Blues')
                    fig.update_layout(template='plotly_dark', height=400)
                    st.plotly_chart(fig, use_container_width=True)
                    
                    st.dataframe(keywords_df, use_container_width=True, hide_index=True)
                else:
                    st.info("No keywords found")
                
            except Exception as e:
                st.error(f"Error in keyword extraction: {str(e)}")
        
        with analysis_tabs[4]:
            st.markdown("##### 🔊 Text-to-Speech")
            
            try:
                from gtts import gTTS
                import tempfile
                
                st.markdown("Convert your text to speech audio.")
                
                # Language selection
                col1, col2 = st.columns([2, 1])
                with col1:
                    tts_text = st.text_area(
                        "Text to convert to speech:",
                        value=text_content[:500] if len(text_content) > 500 else text_content,
                        height=150,
                        help="Enter text or use the loaded text (truncated to 500 chars for demo)"
                    )
                
                with col2:
                    st.markdown("##### Settings")
                    tts_language = st.selectbox(
                        "Language",
                        options=[
                            ("English", "en"),
                            ("Spanish", "es"),
                            ("French", "fr"),
                            ("German", "de"),
                            ("Italian", "it"),
                            ("Portuguese", "pt"),
                            ("Hindi", "hi"),
                            ("Japanese", "ja"),
                            ("Korean", "ko"),
                            ("Chinese", "zh-cn")
                        ],
                        format_func=lambda x: x[0],
                        index=0
                    )
                    
                    tts_slow = st.checkbox("Slow speech", value=False)
                
                if st.button("🎤 Generate Speech", key="generate_tts"):
                    if tts_text.strip():
                        with st.spinner("Generating speech..."):
                            try:
                                # Generate TTS
                                tts = gTTS(text=tts_text, lang=tts_language[1], slow=tts_slow)
                                
                                # Save to temporary MP3 file first
                                tts_mp3_filename = "generated_speech.mp3"
                                tts.save(tts_mp3_filename)
                                
                                # Convert MP3 to WAV
                                tts_wav_filename = "generated_speech.wav"
                                try:
                                    from pydub import AudioSegment
                                    audio = AudioSegment.from_mp3(tts_mp3_filename)
                                    audio.export(tts_wav_filename, format="wav")
                                    audio_file_for_download = tts_wav_filename
                                    download_mime = "audio/wav"
                                    download_filename = "text_to_speech.wav"
                                    st.success("✅ Speech generated successfully in WAV format!")
                                except Exception as conv_error:
                                    st.warning(f"⚠️ Could not convert to WAV (FFmpeg may not be installed). Using MP3 format.")
                                    audio_file_for_download = tts_mp3_filename
                                    download_mime = "audio/mp3"
                                    download_filename = "text_to_speech.mp3"
                                    st.info("💡 To enable WAV conversion, install FFmpeg: https://ffmpeg.org/download.html")
                                
                                # Play audio (use MP3 for playback compatibility)
                                st.markdown("##### 🎧 Generated Audio")
                                st.audio(tts_mp3_filename)
                                
                                # Download button with WAV format
                                with open(audio_file_for_download, "rb") as f:
                                    st.download_button(
                                        "📥 Download Audio (WAV)",
                                        f.read(),
                                        file_name=download_filename,
                                        mime=download_mime
                                    )
                                
                                # Stats
                                col1, col2, col3 = st.columns(3)
                                import os
                                file_size = os.path.getsize(audio_file_for_download) / 1024
                                col1.metric("Text Length", f"{len(tts_text)} chars")
                                col2.metric("Language", tts_language[0])
                                col3.metric("File Size", f"{file_size:.1f} KB")
                                
                            except Exception as e:
                                st.error(f"Error generating speech: {str(e)}")
                    else:
                        st.warning("Please enter some text to convert.")
                
                st.markdown("---")
                st.markdown("##### 🎙️ Supported Features")
                st.markdown("""
                - 🌍 Multiple language support (10+ languages)
                - 🎚️ Normal and slow speech speed
                - 💾 Download generated audio as WAV format
                - 🔊 Instant playback in browser
                - 🎯 WAV format ready for Speech-to-Text testing
                """)
                
            except ImportError:
                st.warning("⚠️ gTTS not installed. Install it with: `pip install gTTS`")
                st.info("gTTS (Google Text-to-Speech) provides free text-to-speech conversion.")
        
        with analysis_tabs[5]:
            st.markdown("##### 🎤 Speech-to-Text")
            
            try:
                import speech_recognition as sr
                
                st.markdown("Convert audio files containing speech into text.")
                
                col1, col2 = st.columns([2, 1])
                
                with col2:
                    st.markdown("##### Settings")
                    stt_engine = st.selectbox(
                        "Recognition Engine",
                        options=[
                            ("Google Speech Recognition", "google"),
                            ("Sphinx (Offline)", "sphinx")
                        ],
                        format_func=lambda x: x[0],
                        index=0,
                        key="text_section_stt_engine"
                    )
                    st.info("💡 Google: High accuracy (needs internet)\n\nSphinx: Works offline")
                
                with col1:
                    st.markdown("##### Upload Audio File")
                    
                    # Quick test option
                    with st.expander("🧪 Need a test audio file?"):
                        st.markdown("**Quick Test:** Generate speech from text, then transcribe it back!")
                        test_text = st.text_input("Enter test text:", "Hello, this is a test of speech recognition", key="test_stt_text")
                        if st.button("🎤 Generate Test Audio", key="gen_test_audio"):
                            try:
                                from gtts import gTTS
                                tts = gTTS(text=test_text, lang='en', slow=False)
                                test_audio_file = "test_speech.mp3"
                                tts.save(test_audio_file)
                                st.success("✅ Test audio generated!")
                                st.audio(test_audio_file)
                                st.info("💡 Now download this audio and upload it above to test transcription!")
                                with open(test_audio_file, "rb") as f:
                                    st.download_button(
                                        "📥 Download Test Audio",
                                        f.read(),
                                        file_name="test_speech.mp3",
                                        mime="audio/mp3"
                                    )
                            except Exception as e:
                                st.error(f"Error generating test audio: {str(e)}")
                    
                    stt_audio_file = st.file_uploader(
                        "Upload audio with speech",
                        type=["wav", "mp3", "flac", "ogg", "m4a"],
                        help="Upload an audio file containing speech to transcribe",
                        key="text_section_audio"
                    )
                    
                    if stt_audio_file:
                        # Save uploaded audio
                        original_filename = f"temp_stt_original.{stt_audio_file.name.split('.')[-1]}"
                        with open(original_filename, "wb") as f:
                            f.write(stt_audio_file.read())
                        
                        st.audio(original_filename)
                        
                        col_a, col_b = st.columns(2)
                        with col_a:
                            file_size = os.path.getsize(original_filename) / 1024
                            st.metric("File Size", f"{file_size:.1f} KB")
                        with col_b:
                            st.metric("Format", stt_audio_file.type.split('/')[-1].upper())
                        
                        st.markdown("---")
                        
                        # Audio quality check
                        try:
                            import wave
                            with wave.open(original_filename, 'rb') as wav_file:
                                channels = wav_file.getnchannels()
                                sample_width = wav_file.getsampwidth()
                                framerate = wav_file.getframerate()
                                n_frames = wav_file.getnframes()
                                duration = n_frames / float(framerate)
                                
                                st.markdown("##### 🔍 Audio Properties")
                                prop_col1, prop_col2, prop_col3, prop_col4 = st.columns(4)
                                prop_col1.metric("Channels", "Stereo" if channels == 2 else "Mono")
                                prop_col2.metric("Sample Rate", f"{framerate} Hz")
                                prop_col3.metric("Duration", f"{duration:.1f}s")
                                prop_col4.metric("Bit Depth", f"{sample_width * 8}-bit")
                                
                                # Check for common issues
                                if framerate < 8000:
                                    st.warning("⚠️ Sample rate is very low. Speech recognition may not work well.")
                                elif framerate < 16000:
                                    st.info("💡 Sample rate is low. For best results, use 16kHz or higher.")
                                
                                if duration < 0.5:
                                    st.warning("⚠️ Audio is very short. Ensure it contains speech.")
                                elif duration > 60:
                                    st.info("💡 Long audio detected. Consider splitting for better accuracy.")
                        except Exception as prop_err:
                            st.info(f"Note: Could not read audio properties ({str(prop_err)})")
                        
                        st.markdown("---")
                        
                        if st.button("🎙️ Transcribe to Text", key="stt_transcribe_btn"):
                            with st.spinner("🔄 Transcribing audio... Please wait."):
                                try:
                                    file_ext = stt_audio_file.name.split('.')[-1].lower()
                                    wav_filename = original_filename
                                    conversion_needed = file_ext not in ["wav", "flac", "aiff", "aif"]
                                    
                                    # Convert to WAV if needed (MP3, M4A, OGG, etc.)
                                    if conversion_needed:
                                        st.info(f"🔄 Converting {file_ext.upper()} to WAV format...")
                                        
                                        # Try Method 1: pydub with FFmpeg
                                        try:
                                            from pydub import AudioSegment
                                            
                                            # Load the audio file
                                            if file_ext == "mp3":
                                                audio = AudioSegment.from_mp3(original_filename)
                                            elif file_ext == "ogg":
                                                audio = AudioSegment.from_ogg(original_filename)
                                            else:
                                                audio = AudioSegment.from_file(original_filename)
                                            
                                            # Export as WAV with standard settings
                                            wav_filename = "temp_stt_converted.wav"
                                            audio.export(
                                                wav_filename,
                                                format="wav",
                                                parameters=["-ar", "16000", "-ac", "1"]  # 16kHz, mono
                                            )
                                            st.success("✅ Successfully converted to WAV format!")
                                            
                                        except (FileNotFoundError, RuntimeError) as ffmpeg_err:
                                            # Method 2: Try using moviepy as alternative
                                            st.warning("⚠️ FFmpeg not available. Trying alternative method...")
                                            
                                            try:
                                                import io
                                                from pydub import AudioSegment
                                                from pydub.utils import which
                                                
                                                # Check if we can use simpleaudio or any other method
                                                audio_bytes = stt_audio_file.getvalue()
                                                audio = AudioSegment.from_file(io.BytesIO(audio_bytes), format=file_ext)
                                                
                                                wav_filename = "temp_stt_converted.wav"
                                                audio.export(wav_filename, format="wav")
                                                st.success("✅ Converted using alternative method!")
                                                
                                            except Exception as alt_err:
                                                st.error("❌ Could not convert audio file")
                                                st.markdown(f"""
                                                **To use MP3/M4A/OGG files, install FFmpeg:**
                                                
                                                1. Download from: https://www.gyan.dev/ffmpeg/builds/ffmpeg-release-essentials.zip
                                                2. Extract to `C:\\ffmpeg`
                                                3. Add `C:\\ffmpeg\\bin` to System PATH
                                                4. Restart this app
                                                
                                                **Or:** Use WAV format directly (no conversion needed)
                                                
                                                See `FFMPEG_INSTALL_GUIDE.md` for detailed instructions.
                                                """)
                                                raise Exception(f"Audio conversion failed. Please install FFmpeg or use WAV format.")
                                                
                                        except Exception as conv_err:
                                            st.error(f"❌ Conversion error: {str(conv_err)}")
                                            raise
                                    else:
                                        st.info(f"✅ Audio is in {file_ext.upper()} format (compatible)")
                                    
                                    recognizer = sr.Recognizer()
                                    
                                    # Load and transcribe
                                    with sr.AudioFile(wav_filename) as source:
                                        recognizer.adjust_for_ambient_noise(source, duration=0.5)
                                        audio_data = recognizer.record(source)
                                        
                                        # Perform recognition
                                        try:
                                            if stt_engine[1] == "google":
                                                transcript = recognizer.recognize_google(audio_data)
                                            else:
                                                transcript = recognizer.recognize_sphinx(audio_data)
                                            
                                            st.success("✅ Transcription completed!")
                                            
                                            # Display transcript
                                            st.markdown("##### 📝 Transcribed Text")
                                            st.text_area(
                                                "Transcript",
                                                transcript,
                                                height=200,
                                                key="stt_transcript_display"
                                            )
                                            
                                            # Statistics
                                            words = transcript.split()
                                            sentences = transcript.split('.')
                                            
                                            col1, col2, col3, col4 = st.columns(4)
                                            col1.metric("Words", len(words))
                                            col2.metric("Characters", len(transcript))
                                            col3.metric("Sentences", len([s for s in sentences if s.strip()]))
                                            col4.metric("Engine", stt_engine[0].split()[0])
                                            
                                            # Download transcript
                                            st.download_button(
                                                "📥 Download Transcript",
                                                transcript.encode('utf-8'),
                                                file_name=f"transcript_{stt_audio_file.name}.txt",
                                                mime="text/plain",
                                                key="stt_download_btn"
                                            )
                                            
                                            # Word analysis
                                            if len(words) > 2:
                                                st.markdown("---")
                                                st.markdown("##### 📊 Quick Analysis")
                                                clean_words = [w.lower().strip('.,!?;:"()[]{}') for w in words if len(w) > 2]
                                                word_freq = Counter(clean_words)
                                                top_words = word_freq.most_common(10)
                                                
                                                if top_words:
                                                    st.markdown("**Top 10 Words:**")
                                                    words_df = pd.DataFrame(top_words, columns=['Word', 'Frequency'])
                                                    st.dataframe(words_df, use_container_width=True, hide_index=True)
                                            
                                        except sr.UnknownValueError:
                                            st.error("❌ Could not understand the audio")
                                            with st.expander("� Troubleshooting Tips"):
                                                st.markdown("""
                                                **Common Issues:**
                                                1. **No speech in audio** - Make sure the audio contains spoken words
                                                2. **Poor audio quality** - Background noise, distortion, or very low volume
                                                3. **Wrong language** - Speech recognition expects English by default
                                                4. **Music or singing** - Recognition is optimized for speech, not music
                                                5. **Very short audio** - Need at least 1 second of clear speech
                                                
                                                **What to try:**
                                                - ✅ Switch to the **other recognition engine** (Google ↔ Sphinx)
                                                - ✅ Increase audio volume before uploading
                                                - ✅ Remove background music/noise using an audio editor
                                                - ✅ Re-record with better microphone closer to speaker
                                                - ✅ Ensure audio actually contains human speech
                                                - ✅ Try a different audio file to test
                                                
                                                **Test your setup:**
                                                1. Go to Text Analysis → Text-to-Speech
                                                2. Generate speech from text
                                                3. Use that audio here - it should work perfectly!
                                                """)
                                        except sr.RequestError as e:
                                            st.error(f"❌ Recognition service error: {str(e)}")
                                            st.info("💡 If using Google, check your internet connection")
                                
                                except Exception as e:
                                    error_msg = str(e).lower()
                                    
                                    if "could not be read" in error_msg or "pcm wav" in error_msg:
                                        st.error(f"❌ Cannot read audio file: {file_ext.upper()} format requires FFmpeg")
                                        
                                        with st.expander("� How to Fix - Install FFmpeg", expanded=True):
                                            st.markdown("""
                                            **FFmpeg enables MP3, M4A, OGG, and other formats!**
                                            
                                            **Quick Install (5 minutes):**
                                            1. Download: [ffmpeg-release-essentials.zip](https://www.gyan.dev/ffmpeg/builds/ffmpeg-release-essentials.zip)
                                            2. Extract to `C:\\ffmpeg`
                                            3. Add `C:\\ffmpeg\\bin` to System PATH:
                                               - Press `Win + X` → System
                                               - Advanced system settings → Environment Variables
                                               - Edit "Path" → Add New: `C:\\ffmpeg\\bin`
                                            4. Restart this app
                                            
                                            **Or use WAV format** (no FFmpeg needed):
                                            - Convert your audio to WAV using an online converter
                                            - Or use Text-to-Speech tab to generate WAV test files
                                            
                                            📄 See `FFMPEG_INSTALL_GUIDE.md` for detailed instructions
                                            """)
                                    else:
                                        st.error(f"❌ Error: {str(e)}")
                                        st.info("💡 Check if audio file is corrupted or try a different file")
                    else:
                        st.info("👆 Upload an audio file to transcribe speech to text")
                        
                        # Show format support status
                        col1, col2 = st.columns(2)
                        with col1:
                            st.markdown("**✅ Supported without FFmpeg:**")
                            st.markdown("- WAV\n- FLAC\n- AIFF")
                        
                        with col2:
                            st.markdown("**📦 Requires FFmpeg:**")
                            st.markdown("- MP3\n- M4A\n- OGG")
                        
                        st.info("💡 Install FFmpeg to enable all formats, or use WAV files directly")
                
                st.markdown("---")
                st.markdown("##### 🎙️ Speech-to-Text Features")
                st.markdown("""
                - 🎤 Transcribe audio files to text
                - 🌐 Multiple recognition engines (Google & Sphinx)
                - 📊 Word frequency analysis
                - 💾 Download transcripts as TXT
                - 🎵 Supports WAV, FLAC, AIFF (no setup needed)
                - 🎶 Supports MP3, M4A, OGG (with FFmpeg)
                """)
                st.markdown("""
                - 🎯 **Automatic transcription** of speech in audio files
                - 🌐 **Google Speech Recognition**: High accuracy, requires internet
                - 🖥️ **Sphinx**: Works offline without internet
                - 📊 **Word frequency analysis** of transcribed text
                - 💾 **Download transcript** as text file
                - 🎵 **Format support**: WAV (best), MP3, FLAC, OGG, M4A (needs FFmpeg)
                
                **Best Practices:**
                - **WAV format recommended** for best compatibility
                - Use clear audio with minimal background noise
                - For MP3/M4A: Install FFmpeg or convert to WAV first
                - Speak clearly and at normal pace
                - For long audio, consider splitting into segments
                """)
                
            except ImportError:
                st.warning("⚠️ SpeechRecognition not installed. Install it with: `pip install SpeechRecognition pydub`")
                st.info("For offline recognition: `pip install pocketsphinx`")
        
        with analysis_tabs[6]:
            st.markdown("##### 📚 Advanced NLP Features")
            
            st.info("🚧 Advanced NLP features require additional libraries (spaCy, NLTK, transformers)")
            
            st.markdown("**Planned Features:**")
            st.markdown("""
            - 🏷️ Named Entity Recognition (NER)
            - 🌳 Part-of-Speech Tagging
            - 🔗 Dependency Parsing
            - 📊 Text Classification
            - 🌐 Language Detection
            - 📝 Text Summarization
            - 🔄 Text Translation
            """)
            
            # Simulated NER
            if st.button("🔮 Simulate NER", key="simulate_ner"):
                st.markdown("##### Named Entities (Simulated)")
                simulated_entities = pd.DataFrame({
                    'Entity': ['OpenAI', 'San Francisco', 'GPT-4', 'Python', 'USA'],
                    'Type': ['ORGANIZATION', 'LOCATION', 'PRODUCT', 'TECHNOLOGY', 'LOCATION'],
                    'Count': [3, 1, 2, 5, 1]
                })
                st.dataframe(simulated_entities, use_container_width=True, hide_index=True)
        
        # Download analysis
        st.markdown("---")
        
        analysis_report = f"""
TEXT ANALYSIS REPORT
====================

File Statistics:
- Characters: {len(text_content):,}
- Words: {len(words):,}
- Sentences: {len(sentences):,}
- Lines: {len(lines):,}

Generated: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
"""
        
        st.download_button(
            "📥 Download Analysis Report",
            analysis_report.encode('utf-8'),
            "text_analysis_report.txt",
            "text/plain"
        )
    
    else:
        st.info("👆 Upload a file or enter text to begin analysis.")
        st.markdown("---")
        st.markdown("""
        **Text Analysis Features:**
        - 📊 Comprehensive text statistics
        - 📈 Word frequency analysis
        - 🔤 Character distribution
        - 💭 Sentiment analysis
        - 🏷️ Keyword extraction
        - 📚 Advanced NLP capabilities
        """)

# -----------------------------------------
# Audio Analysis Section
# -----------------------------------------
elif data_type == "🎵 Audio Analysis":
    st.subheader("🎵 Audio Analysis")
    
    audio_file = st.file_uploader(
        "Upload an audio file",
        type=["mp3", "wav", "ogg", "m4a", "flac"],
        help="Supported formats: MP3, WAV, OGG, M4A, FLAC"
    )
    
    if audio_file:
        # Save audio file
        with open("temp_audio.mp3", "wb") as f:
            f.write(audio_file.read())
        
        # Display audio player
        st.markdown("#### 🎧 Audio Player")
        st.audio("temp_audio.mp3")
        
        # Basic metrics
        file_size = os.path.getsize("temp_audio.mp3") / (1024 * 1024)  # MB
        col1, col2, col3, col4 = st.columns(4)
        col1.metric("File Size", f"{file_size:.2f} MB")
        col2.metric("Format", audio_file.type.split('/')[-1].upper())
        col3.metric("File Name", audio_file.name[:20] + "..." if len(audio_file.name) > 20 else audio_file.name)
        col4.metric("Upload Time", datetime.now().strftime("%H:%M:%S"))
        
        st.markdown("---")
        
        # Analysis tabs
        analysis_tabs = st.tabs(["📊 Audio Info", "🌊 Waveform", "📈 Spectrum", "🎤 Transcription"])
        
        with analysis_tabs[0]:
            st.markdown("##### 📊 Audio Properties")
            
            try:
                import librosa
                import numpy as np
                
                # Load audio
                y, sr = librosa.load("temp_audio.mp3", sr=None)
                duration = len(y) / sr
                
                # Metrics
                col1, col2, col3 = st.columns(3)
                col1.metric("Duration", f"{duration:.2f}s")
                col2.metric("Sample Rate", f"{sr:,} Hz")
                col3.metric("Channels", "Mono")
                
                col4, col5, col6 = st.columns(3)
                col4.metric("Total Samples", f"{len(y):,}")
                col5.metric("Bit Depth", "16-bit (estimated)")
                col6.metric("Avg Amplitude", f"{np.mean(np.abs(y)):.4f}")
                
                # Detailed properties
                st.markdown("##### 📋 Detailed Audio Properties")
                props_df = pd.DataFrame({
                    'Property': ['File Name', 'Format', 'Duration', 'Sample Rate', 'Total Samples', 'File Size'],
                    'Value': [
                        audio_file.name,
                        audio_file.type,
                        f"{duration:.2f}s",
                        f"{sr:,} Hz",
                        f"{len(y):,}",
                        f"{file_size:.2f} MB"
                    ]
                })
                st.dataframe(props_df, use_container_width=True, hide_index=True)
                
            except ImportError:
                st.warning("⚠️ Librosa not installed. Install it with: `pip install librosa`")
                st.info("Basic file information only available.")
        
        with analysis_tabs[1]:
            st.markdown("##### 🌊 Waveform Visualization")
            
            try:
                import librosa
                import librosa.display
                import numpy as np
                import plotly.graph_objects as go
                
                # Load audio
                y, sr = librosa.load("temp_audio.mp3", sr=None, duration=60)  # Limit to 60s
                
                # Create time array
                time = np.linspace(0, len(y) / sr, len(y))
                
                # Downsample for plotting
                downsample_factor = max(1, len(y) // 5000)
                time_plot = time[::downsample_factor]
                y_plot = y[::downsample_factor]
                
                # Plot waveform
                fig = go.Figure()
                fig.add_trace(go.Scatter(
                    x=time_plot,
                    y=y_plot,
                    mode='lines',
                    name='Amplitude',
                    line=dict(color='#58a6ff', width=1)
                ))
                fig.update_layout(
                    title='Audio Waveform',
                    xaxis_title='Time (seconds)',
                    yaxis_title='Amplitude',
                    template='plotly_dark',
                    height=400
                )
                st.plotly_chart(fig, use_container_width=True)
                
                # Statistics
                col1, col2, col3, col4 = st.columns(4)
                col1.metric("Max Amplitude", f"{np.max(np.abs(y)):.4f}")
                col2.metric("Min Amplitude", f"{np.min(y):.4f}")
                col3.metric("RMS Energy", f"{np.sqrt(np.mean(y**2)):.4f}")
                col4.metric("Zero Crossings", f"{len(librosa.zero_crossings(y)):,}")
                
            except ImportError:
                st.warning("⚠️ Librosa not installed. Install it with: `pip install librosa`")
        
        with analysis_tabs[2]:
            st.markdown("##### 📈 Frequency Spectrum Analysis")
            
            try:
                import librosa
                import numpy as np
                import plotly.graph_objects as go
                
                # Load audio
                y, sr = librosa.load("temp_audio.mp3", sr=None, duration=30)
                
                # Compute spectrogram
                D = librosa.amplitude_to_db(np.abs(librosa.stft(y)), ref=np.max)
                
                # Plot spectrogram
                fig = go.Figure(data=go.Heatmap(
                    z=D,
                    colorscale='Viridis',
                    colorbar=dict(title='dB')
                ))
                fig.update_layout(
                    title='Spectrogram',
                    xaxis_title='Time Frame',
                    yaxis_title='Frequency Bin',
                    template='plotly_dark',
                    height=400
                )
                st.plotly_chart(fig, use_container_width=True)
                
                # Compute spectral features
                spectral_centroids = librosa.feature.spectral_centroid(y=y, sr=sr)[0]
                spectral_rolloff = librosa.feature.spectral_rolloff(y=y, sr=sr)[0]
                
                col1, col2, col3 = st.columns(3)
                col1.metric("Avg Spectral Centroid", f"{np.mean(spectral_centroids):.0f} Hz")
                col2.metric("Avg Spectral Rolloff", f"{np.mean(spectral_rolloff):.0f} Hz")
                col3.metric("Bandwidth", f"{np.std(spectral_centroids):.0f} Hz")
                
                # Plot spectral features over time
                time_frames = np.linspace(0, len(y) / sr, len(spectral_centroids))
                
                fig_features = go.Figure()
                fig_features.add_trace(go.Scatter(
                    x=time_frames,
                    y=spectral_centroids,
                    mode='lines',
                    name='Spectral Centroid',
                    line=dict(color='#58a6ff')
                ))
                fig_features.add_trace(go.Scatter(
                    x=time_frames,
                    y=spectral_rolloff,
                    mode='lines',
                    name='Spectral Rolloff',
                    line=dict(color='#39d353')
                ))
                fig_features.update_layout(
                    title='Spectral Features Over Time',
                    xaxis_title='Time (seconds)',
                    yaxis_title='Frequency (Hz)',
                    template='plotly_dark',
                    height=350
                )
                st.plotly_chart(fig_features, use_container_width=True)
                
            except ImportError:
                st.warning("⚠️ Librosa not installed. Install it with: `pip install librosa`")
        
        with analysis_tabs[3]:
            st.markdown("##### 🎤 Speech-to-Text Transcription")
            
            try:
                import speech_recognition as sr
                
                st.markdown("Convert speech in audio to text using speech recognition.")
                
                # Recognition engine selection
                col1, col2 = st.columns([2, 1])
                with col2:
                    st.markdown("##### Settings")
                    recognition_engine = st.selectbox(
                        "Recognition Engine",
                        options=[
                            ("Google Speech Recognition", "google"),
                            ("Sphinx (Offline)", "sphinx")
                        ],
                        format_func=lambda x: x[0],
                        index=0
                    )
                    
                    st.info("💡 Google requires internet. Sphinx works offline but is less accurate.")
                
                with col1:
                    if st.button("🎙️ Transcribe Audio", key="transcribe_audio"):
                        with st.spinner("Transcribing audio... This may take a moment."):
                            try:
                                # Check if audio file exists
                                if not os.path.exists("temp_audio.mp3"):
                                    st.error("❌ Audio file not found. Please upload an audio file first.")
                                    raise FileNotFoundError("Audio file not uploaded")
                                
                                # Determine file format
                                file_ext = "temp_audio.mp3".split('.')[-1].lower()
                                wav_file = "temp_audio.mp3"
                                conversion_needed = file_ext not in ["wav", "flac", "aiff", "aif"]
                                
                                # Convert to WAV if needed
                                if conversion_needed:
                                    st.info(f"🔄 Converting {file_ext.upper()} to WAV format...")
                                    
                                    try:
                                        from pydub import AudioSegment
                                        
                                        # Load and convert
                                        if file_ext == "mp3":
                                            audio = AudioSegment.from_mp3("temp_audio.mp3")
                                        else:
                                            audio = AudioSegment.from_file("temp_audio.mp3")
                                        
                                        wav_file = "temp_audio_converted.wav"
                                        audio.export(
                                            wav_file,
                                            format="wav",
                                            parameters=["-ar", "16000", "-ac", "1"]  # 16kHz, mono
                                        )
                                        st.success("✅ Successfully converted to WAV format!")
                                        
                                    except (FileNotFoundError, RuntimeError) as ffmpeg_err:
                                        st.error("❌ FFmpeg not installed - cannot convert MP3/M4A/OGG files")
                                        st.info("💡 Install FFmpeg or upload WAV format. See FFMPEG_INSTALL_GUIDE.md")
                                        raise Exception("FFmpeg required for MP3 conversion")
                                        
                                    except Exception as conv_error:
                                        st.error(f"❌ Conversion failed: {str(conv_error)}")
                                        raise
                                else:
                                    st.info(f"✅ Audio is in {file_ext.upper()} format (compatible)")
                                
                                recognizer = sr.Recognizer()
                                
                                # Load audio file
                                with sr.AudioFile(wav_file) as source:
                                    # Adjust for ambient noise
                                    recognizer.adjust_for_ambient_noise(source, duration=0.5)
                                    audio_data = recognizer.record(source)
                                    
                                    st.info("🔄 Processing audio...")
                                    
                                    # Perform recognition
                                    try:
                                        if recognition_engine[1] == "google":
                                            transcript = recognizer.recognize_google(audio_data)
                                        else:
                                            transcript = recognizer.recognize_sphinx(audio_data)
                                        
                                        st.success("✅ Transcription completed!")
                                        
                                        # Display transcript
                                        st.markdown("##### 📝 Transcribed Text")
                                        st.text_area("Transcript", transcript, height=200)
                                        
                                        # Stats
                                        col1, col2, col3 = st.columns(3)
                                        words = transcript.split()
                                        col1.metric("Words", len(words))
                                        col2.metric("Characters", len(transcript))
                                        col3.metric("Engine", recognition_engine[0])
                                        
                                        # Download transcript
                                        st.download_button(
                                            "📥 Download Transcript",
                                            transcript.encode('utf-8'),
                                            file_name="transcript.txt",
                                            mime="text/plain"
                                        )
                                        
                                        # Word frequency from transcript
                                        if len(words) > 0:
                                            st.markdown("##### 🏷️ Key Words from Transcript")
                                            clean_words = [w.lower().strip('.,!?;:"()[]{}') for w in words if len(w) > 2]
                                            word_freq = Counter(clean_words)
                                            top_words = word_freq.most_common(10)
                                            
                                            if top_words:
                                                keywords_df = pd.DataFrame(top_words, columns=['Word', 'Frequency'])
                                                st.dataframe(keywords_df, use_container_width=True, hide_index=True)
                                        
                                    except sr.UnknownValueError:
                                        st.error("❌ Could not understand the audio. The speech may be unclear or the audio quality is too low.")
                                        st.info("💡 Try using the other recognition engine or ensure audio has clear speech")
                                    except sr.RequestError as e:
                                        st.error(f"❌ Could not request results from speech recognition service: {str(e)}")
                                        st.info("💡 If using Google, check your internet connection")
                                    
                            except Exception as e:
                                st.error(f"❌ Error during transcription: {str(e)}")
                                st.info("💡 For non-WAV audio, install FFmpeg for automatic conversion:\n- Download: https://ffmpeg.org/download.html\n- Or use WAV format directly")
                
                st.markdown("---")
                st.markdown("##### 🎙️ Speech Recognition Features")
                st.markdown("""
                - 🌐 **Google Speech Recognition**: High accuracy, requires internet
                - 🖥️ **Sphinx (CMU)**: Offline recognition, works without internet
                - 🎯 Automatic ambient noise adjustment
                - 📊 Word frequency analysis from transcript
                - 💾 Download transcript as text file
                - 🔄 **Auto-format conversion**: All audio formats automatically converted to WAV
                
                **Supported Audio Formats**: MP3, WAV, FLAC, OGG, M4A (all formats work!)
                """)
                
            except ImportError:
                st.warning("⚠️ SpeechRecognition not installed. Install it with: `pip install SpeechRecognition pydub`")
                st.info("For offline recognition, also install: `pip install pocketsphinx`")
        
        # Cleanup
        st.markdown("---")
        if st.button("🗑️ Clear Audio", key="clear_audio"):
            if os.path.exists("temp_audio.mp3"):
                os.remove("temp_audio.mp3")
            st.rerun()
    
    else:
        st.info("👆 Upload an audio file to begin analysis.")
        st.markdown("---")
        st.markdown("""
        **Audio Analysis Features:**
        - 🎧 Audio playback
        - 📊 Metadata extraction
        - 🌊 Waveform visualization
        - 📈 Spectrum analysis
        - 🎤 Speech-to-text transcription
        - 🎵 Music feature extraction
        - 🔊 Noise reduction
        """)

# -----------------------------------------
# Image Analysis Section
# -----------------------------------------
elif data_type == "🖼️ Image Analysis":
    st.subheader("🖼️ Image Analysis")
    
    # File uploader for images
    image_file = st.file_uploader(
        "Upload an image file",
        type=["jpg", "jpeg", "png", "bmp", "gif", "webp", "tiff"],
        help="Supported formats: JPG, PNG, BMP, GIF, WebP, TIFF"
    )
    
    if image_file:
        # Save uploaded file temporarily
        file_extension = image_file.name.split('.')[-1]
        temp_image_path = f"temp_image.{file_extension}"
        
        with open(temp_image_path, "wb") as f:
            f.write(image_file.read())
        
        # Display image
        st.markdown("#### 🖼️ Original Image")
        from PIL import Image
        original_image = Image.open(temp_image_path)
        st.image(original_image, use_container_width=True)
        
        # Image metadata
        col1, col2, col3, col4 = st.columns(4)
        file_size = os.path.getsize(temp_image_path) / 1024  # KB
        col1.metric("File Size", f"{file_size:.2f} KB")
        col2.metric("Format", original_image.format)
        col3.metric("Dimensions", f"{original_image.width}x{original_image.height}")
        col4.metric("Mode", original_image.mode)
        
        st.markdown("---")
        
        # Analysis tabs
        analysis_tabs = st.tabs([
            "📊 Image Info", 
            "🎨 Color Analysis", 
            "✂️ Background Remove", 
            "🔍 Edge Detection",
            "🎯 Filters & Effects",
            "📐 Transformations"
        ])
        
        with analysis_tabs[0]:
            st.markdown("##### 📊 Image Information")
            
            import numpy as np
            img_array = np.array(original_image)
            
            # Basic info
            info_col1, info_col2, info_col3 = st.columns(3)
            info_col1.metric("Width", f"{original_image.width} px")
            info_col2.metric("Height", f"{original_image.height} px")
            info_col3.metric("Total Pixels", f"{original_image.width * original_image.height:,}")
            
            info_col4, info_col5, info_col6 = st.columns(3)
            info_col4.metric("Color Mode", original_image.mode)
            info_col5.metric("Aspect Ratio", f"{original_image.width/original_image.height:.2f}:1")
            info_col6.metric("File Format", original_image.format)
            
            # Detailed properties
            st.markdown("##### 📋 Detailed Properties")
            props_df = pd.DataFrame({
                'Property': ['File Name', 'Format', 'Dimensions', 'Color Mode', 'Total Pixels', 'File Size', 'DPI (if available)'],
                'Value': [
                    image_file.name,
                    original_image.format,
                    f"{original_image.width}x{original_image.height}",
                    original_image.mode,
                    f"{original_image.width * original_image.height:,}",
                    f"{file_size:.2f} KB",
                    str(original_image.info.get('dpi', 'Not specified'))
                ]
            })
            st.dataframe(props_df, use_container_width=True, hide_index=True)
            
            # Image statistics
            if original_image.mode in ['RGB', 'RGBA']:
                st.markdown("##### 📊 Color Statistics")
                
                if original_image.mode == 'RGBA':
                    img_rgb = original_image.convert('RGB')
                    img_array = np.array(img_rgb)
                else:
                    img_array = np.array(original_image)
                
                stat_col1, stat_col2, stat_col3 = st.columns(3)
                stat_col1.metric("Avg Red", f"{np.mean(img_array[:,:,0]):.1f}")
                stat_col2.metric("Avg Green", f"{np.mean(img_array[:,:,1]):.1f}")
                stat_col3.metric("Avg Blue", f"{np.mean(img_array[:,:,2]):.1f}")
                
                stat_col4, stat_col5, stat_col6 = st.columns(3)
                stat_col4.metric("Brightness", f"{np.mean(img_array):.1f}")
                stat_col5.metric("Contrast", f"{np.std(img_array):.1f}")
                stat_col6.metric("Unique Colors", f"{len(np.unique(img_array.reshape(-1, img_array.shape[2]), axis=0)):,}")
        
        with analysis_tabs[1]:
            st.markdown("##### 🎨 Color Analysis")
            
            import plotly.express as px
            import plotly.graph_objects as go
            
            if original_image.mode in ['RGB', 'RGBA']:
                if original_image.mode == 'RGBA':
                    img_rgb = original_image.convert('RGB')
                    img_array = np.array(img_rgb)
                else:
                    img_array = np.array(original_image)
                
                # Color histograms
                st.markdown("##### 📊 RGB Histograms")
                
                fig = go.Figure()
                colors = ['red', 'green', 'blue']
                names = ['Red', 'Green', 'Blue']
                
                for i, (color, name) in enumerate(zip(colors, names)):
                    hist, bins = np.histogram(img_array[:,:,i].flatten(), bins=50)
                    fig.add_trace(go.Scatter(
                        x=bins[:-1],
                        y=hist,
                        mode='lines',
                        name=name,
                        line=dict(color=color, width=2),
                        fill='tozeroy'
                    ))
                
                fig.update_layout(
                    title='RGB Color Distribution',
                    xaxis_title='Pixel Value (0-255)',
                    yaxis_title='Frequency',
                    template='plotly_dark',
                    height=400
                )
                st.plotly_chart(fig, use_container_width=True)
                
                # Dominant colors
                st.markdown("##### 🎨 Dominant Colors")
                
                from collections import Counter
                
                # Reshape image to list of pixels
                pixels = img_array.reshape(-1, 3)
                
                # Sample pixels for performance
                sample_size = min(10000, len(pixels))
                sampled_pixels = pixels[np.random.choice(len(pixels), sample_size, replace=False)]
                
                # Round to reduce unique colors
                rounded_pixels = (sampled_pixels // 32) * 32
                
                # Count colors
                pixel_tuples = [tuple(p) for p in rounded_pixels]
                color_counts = Counter(pixel_tuples).most_common(10)
                
                # Display dominant colors
                cols = st.columns(5)
                for idx, ((r, g, b), count) in enumerate(color_counts[:5]):
                    with cols[idx]:
                        color_hex = f"#{r:02x}{g:02x}{b:02x}"
                        st.markdown(
                            f"""
                            <div style="background-color: {color_hex}; 
                                        width: 100%; 
                                        height: 100px; 
                                        border-radius: 10px;
                                        border: 2px solid #30363d;
                                        display: flex;
                                        align-items: center;
                                        justify-content: center;
                                        color: {'white' if (r+g+b) < 384 else 'black'};
                                        font-weight: bold;">
                                {color_hex}
                            </div>
                            """,
                            unsafe_allow_html=True
                        )
                        st.caption(f"RGB: ({r}, {g}, {b})")
        
        with analysis_tabs[2]:
            st.markdown("##### ✂️ Background Removal")
            
            st.info("🎯 Remove background from images automatically using AI")
            
            if st.button("🔮 Remove Background", key="remove_bg"):
                try:
                    from rembg import remove
                    
                    with st.spinner("Removing background... This may take a moment..."):
                        # Read image
                        with open(temp_image_path, "rb") as input_file:
                            input_data = input_file.read()
                        
                        # Remove background
                        output_data = remove(input_data)
                        
                        # Save result
                        output_path = "temp_image_nobg.png"
                        with open(output_path, "wb") as output_file:
                            output_file.write(output_data)
                        
                        st.success("✅ Background removed successfully!")
                        
                        # Display comparison
                        col1, col2 = st.columns(2)
                        with col1:
                            st.markdown("**Original**")
                            st.image(temp_image_path, use_container_width=True)
                        
                        with col2:
                            st.markdown("**Background Removed**")
                            st.image(output_path, use_container_width=True)
                        
                        # Download button
                        with open(output_path, "rb") as f:
                            st.download_button(
                                "📥 Download Image (No Background)",
                                f.read(),
                                file_name="image_no_background.png",
                                mime="image/png"
                            )
                        
                except ImportError:
                    st.error("⚠️ rembg not installed. Install it with: `pip install rembg`")
                    st.info("rembg is an AI-powered background removal tool.")
                except Exception as e:
                    st.error(f"Error removing background: {str(e)}")
            
            st.markdown("---")
            st.markdown("##### 📖 About Background Removal")
            st.markdown("""
            **Background Removal** uses AI to automatically detect and remove backgrounds from images.
            
            **Use Cases:**
            - 📸 Product photography
            - 👤 Profile pictures
            - 🎨 Graphic design
            - 🖼️ Image compositing
            """)
        
        with analysis_tabs[3]:
            st.markdown("##### 🔍 Edge Detection")
            
            try:
                import cv2
                
                # Convert PIL to OpenCV format
                img_cv = cv2.imread(temp_image_path)
                gray = cv2.cvtColor(img_cv, cv2.COLOR_BGR2GRAY)
                
                # Edge detection options
                edge_method = st.selectbox(
                    "Select edge detection method:",
                    ["Canny", "Sobel", "Laplacian", "Prewitt"]
                )
                
                if st.button("🔍 Detect Edges", key="detect_edges"):
                    with st.spinner(f"Applying {edge_method} edge detection..."):
                        
                        if edge_method == "Canny":
                            threshold1 = st.slider("Threshold 1", 0, 255, 50)
                            threshold2 = st.slider("Threshold 2", 0, 255, 150)
                            edges = cv2.Canny(gray, threshold1, threshold2)
                        
                        elif edge_method == "Sobel":
                            sobel_x = cv2.Sobel(gray, cv2.CV_64F, 1, 0, ksize=5)
                            sobel_y = cv2.Sobel(gray, cv2.CV_64F, 0, 1, ksize=5)
                            edges = np.sqrt(sobel_x**2 + sobel_y**2)
                            edges = np.uint8(edges / edges.max() * 255)
                        
                        elif edge_method == "Laplacian":
                            edges = cv2.Laplacian(gray, cv2.CV_64F)
                            edges = np.uint8(np.absolute(edges))
                        
                        else:  # Prewitt
                            kernelx = np.array([[1,1,1],[0,0,0],[-1,-1,-1]])
                            kernely = np.array([[-1,0,1],[-1,0,1],[-1,0,1]])
                            prewitt_x = cv2.filter2D(gray, -1, kernelx)
                            prewitt_y = cv2.filter2D(gray, -1, kernely)
                            edges = prewitt_x + prewitt_y
                        
                        # Display results
                        col1, col2 = st.columns(2)
                        with col1:
                            st.markdown("**Original (Grayscale)**")
                            st.image(gray, use_container_width=True, clamp=True)
                        
                        with col2:
                            st.markdown(f"**{edge_method} Edges**")
                            st.image(edges, use_container_width=True, clamp=True)
                        
                        # Save and download
                        edge_path = "temp_edges.png"
                        cv2.imwrite(edge_path, edges)
                        
                        with open(edge_path, "rb") as f:
                            st.download_button(
                                "📥 Download Edge Image",
                                f.read(),
                                file_name=f"edges_{edge_method.lower()}.png",
                                mime="image/png"
                            )
                
            except ImportError:
                st.warning("⚠️ OpenCV not installed. Install it with: `pip install opencv-python`")
        
        with analysis_tabs[4]:
            st.markdown("##### 🎯 Filters & Effects")
            
            try:
                from PIL import ImageFilter, ImageEnhance
                
                filter_type = st.selectbox(
                    "Select filter/effect:",
                    [
                        "Blur",
                        "Sharpen",
                        "Edge Enhance",
                        "Emboss",
                        "Contour",
                        "Brightness",
                        "Contrast",
                        "Saturation",
                        "Grayscale",
                        "Sepia"
                    ]
                )
                
                if st.button("✨ Apply Filter", key="apply_filter"):
                    with st.spinner(f"Applying {filter_type} filter..."):
                        result_image = original_image.copy()
                        
                        if filter_type == "Blur":
                            intensity = st.slider("Blur intensity", 1, 10, 5)
                            result_image = result_image.filter(ImageFilter.GaussianBlur(intensity))
                        
                        elif filter_type == "Sharpen":
                            result_image = result_image.filter(ImageFilter.SHARPEN)
                        
                        elif filter_type == "Edge Enhance":
                            result_image = result_image.filter(ImageFilter.EDGE_ENHANCE_MORE)
                        
                        elif filter_type == "Emboss":
                            result_image = result_image.filter(ImageFilter.EMBOSS)
                        
                        elif filter_type == "Contour":
                            result_image = result_image.filter(ImageFilter.CONTOUR)
                        
                        elif filter_type == "Brightness":
                            factor = st.slider("Brightness factor", 0.5, 2.0, 1.0)
                            enhancer = ImageEnhance.Brightness(result_image)
                            result_image = enhancer.enhance(factor)
                        
                        elif filter_type == "Contrast":
                            factor = st.slider("Contrast factor", 0.5, 2.0, 1.0)
                            enhancer = ImageEnhance.Contrast(result_image)
                            result_image = enhancer.enhance(factor)
                        
                        elif filter_type == "Saturation":
                            factor = st.slider("Saturation factor", 0.0, 2.0, 1.0)
                            enhancer = ImageEnhance.Color(result_image)
                            result_image = enhancer.enhance(factor)
                        
                        elif filter_type == "Grayscale":
                            result_image = result_image.convert('L')
                        
                        elif filter_type == "Sepia":
                            # Convert to sepia
                            img_array = np.array(result_image.convert('RGB'))
                            sepia_filter = np.array([[0.393, 0.769, 0.189],
                                                    [0.349, 0.686, 0.168],
                                                    [0.272, 0.534, 0.131]])
                            sepia_img = img_array.dot(sepia_filter.T)
                            sepia_img = np.clip(sepia_img, 0, 255).astype(np.uint8)
                            result_image = Image.fromarray(sepia_img)
                        
                        # Display comparison
                        col1, col2 = st.columns(2)
                        with col1:
                            st.markdown("**Original**")
                            st.image(original_image, use_container_width=True)
                        
                        with col2:
                            st.markdown(f"**{filter_type} Applied**")
                            st.image(result_image, use_container_width=True)
                        
                        # Save and download
                        filtered_path = "temp_filtered.png"
                        result_image.save(filtered_path)
                        
                        with open(filtered_path, "rb") as f:
                            st.download_button(
                                "📥 Download Filtered Image",
                                f.read(),
                                file_name=f"filtered_{filter_type.lower().replace(' ', '_')}.png",
                                mime="image/png"
                            )
                
            except Exception as e:
                st.error(f"Error applying filter: {str(e)}")
        
        with analysis_tabs[5]:
            st.markdown("##### 📐 Image Transformations")
            
            transformation = st.selectbox(
                "Select transformation:",
                ["Rotate", "Flip Horizontal", "Flip Vertical", "Resize", "Crop"]
            )
            
            if st.button("🔄 Apply Transformation", key="apply_transform"):
                with st.spinner(f"Applying {transformation}..."):
                    result_image = original_image.copy()
                    
                    if transformation == "Rotate":
                        angle = st.slider("Rotation angle (degrees)", 0, 360, 90)
                        result_image = result_image.rotate(angle, expand=True)
                    
                    elif transformation == "Flip Horizontal":
                        result_image = result_image.transpose(Image.FLIP_LEFT_RIGHT)
                    
                    elif transformation == "Flip Vertical":
                        result_image = result_image.transpose(Image.FLIP_TOP_BOTTOM)
                    
                    elif transformation == "Resize":
                        scale = st.slider("Scale percentage", 10, 200, 100)
                        new_width = int(original_image.width * scale / 100)
                        new_height = int(original_image.height * scale / 100)
                        result_image = result_image.resize((new_width, new_height), Image.Resampling.LANCZOS)
                    
                    elif transformation == "Crop":
                        st.info("Crop to center square")
                        size = min(original_image.width, original_image.height)
                        left = (original_image.width - size) // 2
                        top = (original_image.height - size) // 2
                        result_image = result_image.crop((left, top, left + size, top + size))
                    
                    # Display comparison
                    col1, col2 = st.columns(2)
                    with col1:
                        st.markdown("**Original**")
                        st.image(original_image, use_container_width=True)
                    
                    with col2:
                        st.markdown(f"**{transformation} Applied**")
                        st.image(result_image, use_container_width=True)
                    
                    # Display new dimensions
                    st.info(f"New dimensions: {result_image.width}x{result_image.height} (Original: {original_image.width}x{original_image.height})")
                    
                    # Save and download
                    transformed_path = "temp_transformed.png"
                    result_image.save(transformed_path)
                    
                    with open(transformed_path, "rb") as f:
                        st.download_button(
                            "📥 Download Transformed Image",
                            f.read(),
                            file_name=f"transformed_{transformation.lower().replace(' ', '_')}.png",
                            mime="image/png"
                        )
        
        # Cleanup
        st.markdown("---")
        if st.button("🗑️ Clear Images", key="clear_images"):
            for file in ["temp_image.jpg", "temp_image.png", "temp_image.jpeg", 
                        "temp_image_nobg.png", "temp_edges.png", "temp_filtered.png", 
                        "temp_transformed.png"]:
                if os.path.exists(file):
                    os.remove(file)
            st.rerun()
    
    else:
        st.info("👆 Upload an image file to begin analysis.")
        st.markdown("---")
        st.markdown("""
        **Image Analysis Features:**
        - 📊 Comprehensive image metadata
        - 🎨 Color analysis and histograms
        - ✂️ AI-powered background removal
        - 🔍 Edge detection algorithms
        - 🎯 Filters and visual effects
        - 📐 Image transformations (rotate, flip, resize)
        - 🖼️ Multiple format support
        """)

# Footer
st.markdown("---")
st.caption("🎬 DataSense Unstructured Data Explorer | Built with Streamlit")
