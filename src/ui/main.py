import os
import sys

import streamlit as st

project_root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

import src.controller.controller as c  # noqa: E402


def show_preview(page_html, height=200):
    """Render the escaped preview page; st.iframe replaces components.html in recent Streamlit."""
    if hasattr(st, 'iframe'):
        st.iframe(page_html, height=height)
    else:
        st.components.v1.html(page_html, height=height, scrolling=True)


st.set_page_config(
    page_title="Social Media Content Moderator",
    page_icon="🛡️",
    layout="wide"
)

st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .section-header {
        font-size: 1.5rem;
        font-weight: bold;
        color: #2c3e50;
        margin-top: 1.5rem;
        margin-bottom: 1rem;
        border-bottom: 2px solid #3498db;
        padding-bottom: 0.5rem;
    }
    .category-safe {
        background-color: #d4edda;
        color: #155724;
        padding: 0.5rem 1rem;
        border-radius: 5px;
        font-weight: bold;
    }
    .category-needs-review {
        background-color: #fff3cd;
        color: #856404;
        padding: 0.5rem 1rem;
        border-radius: 5px;
        font-weight: bold;
    }
    .category-violation {
        background-color: #f8d7da;
        color: #721c24;
        padding: 0.5rem 1rem;
        border-radius: 5px;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="main-header">🛡️ Social Media Content Moderator</div>', unsafe_allow_html=True)
st.markdown("**Automated content analysis using Formal Language Theory**")
st.markdown("---")

with st.sidebar:
    st.header("⚙️ Options")
    
    mode = st.radio(
        "Select Mode:",
        ["Complete Pipeline", "Preprocessing Only", "Moderation Only", "Validation Only"]
    )
    
    st.markdown("---")
    st.markdown("### About")
    st.markdown("""
    This tool uses:
    - **Regular Expressions** for tokenization
    - **DFA** for content classification
    - **FST** for transformations
    - **CFG** for validation
    """)
    
    st.markdown("---")
    st.markdown("### Categories")
    st.markdown("🟢 **Safe**: No violations")
    st.markdown("🟡 **Needs Review**: Offensive content")
    st.markdown("🔴 **Violation**: Hate speech or spam")

st.markdown('<div class="section-header">📝 Input Post</div>', unsafe_allow_html=True)

post_text = st.text_area(
    "Enter your post:",
    height=150,
    placeholder="Example: Hello @user! Check out #Python at https://python.org 😊\n\nTry formatting:\n- *bold text*\n- -italic text-\n- _underlined_\n- $x^2 + y^2 = z^2$ (LaTeX formulas)"
)

col1, col2 = st.columns([1, 1])
with col1:
    analyze_button = st.button("🔍 Analyze", type="primary", use_container_width=True)
with col2:
    clear_button = st.button("🗑️ Clear", use_container_width=True)

if clear_button:
    st.rerun()

if analyze_button and post_text:
    
    with st.spinner("Processing..."):
        
        try:
            if mode == "Complete Pipeline":
                result = c.process_complete_pipeline(post_text)
                
                if result['success']:
                    data = result['data']
                    
                    st.markdown('<div class="section-header">1️⃣ Preprocessing Results</div>', unsafe_allow_html=True)
                    
                    preprocessing = data['preprocessing']
                    
                    col1, col2, col3, col4 = st.columns(4)
                    with col1:
                        st.metric("Mentions", preprocessing['stats']['mention_count'])
                    with col2:
                        st.metric("Hashtags", preprocessing['stats']['hashtag_count'])
                    with col3:
                        st.metric("URLs", preprocessing['stats']['url_count'])
                    with col4:
                        st.metric("Emojis", preprocessing['stats']['emoji_count'])
                    
                    with st.expander("View Extracted Elements"):
                        st.json({
                            'mentions': preprocessing['mentions'],
                            'hashtags': preprocessing['hashtags'],
                            'urls': preprocessing['urls'],
                            'emojis': preprocessing['emojis'],
                            'normalized_text': preprocessing['normalized_text']
                        })
                    
                    st.markdown('<div class="section-header">2️⃣ Content Moderation</div>', unsafe_allow_html=True)
                    
                    moderation = data['moderation']
                    category = moderation['category']
                    
                    col1, col2 = st.columns([1, 2])
                    
                    with col1:
                        if category == 'safe':
                            st.markdown('<div class="category-safe">✅ SAFE</div>', unsafe_allow_html=True)
                        elif category == 'needs_review':
                            st.markdown('<div class="category-needs-review">⚠️ NEEDS REVIEW</div>', unsafe_allow_html=True)
                        else:
                            st.markdown('<div class="category-violation">🚫 VIOLATION</div>', unsafe_allow_html=True)
                    
                    with col2:
                        if moderation['violations']:
                            st.warning(f"**Violations detected:** {len(moderation['violations'])}")
                            for violation in moderation['violations']:
                                st.text(f"• {violation}")
                        else:
                            st.success("No violations detected")
                    
                    st.markdown('<div class="section-header">3️⃣ Content Transformation</div>', unsafe_allow_html=True)
                    
                    transformation = data['transformation']
                    
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        st.markdown("**Original Text:**")
                        st.text(transformation['original_text'])
                    
                    with col2:
                        st.markdown("**Transformed Text:**")
                        st.text(transformation['transformed_text'])
                        if transformation['replacements']:
                            st.caption(f"Replaced {len(transformation['replacements'])} word(s): {', '.join(transformation['replacements'])}")
                    
                    if transformation['warning']:
                        st.error(f"⚠️ **Warning:** {transformation['warning']}")
                    
                    with st.expander("View Suggested Actions"):
                        for action in transformation['suggested_actions']:
                            auto = "🤖 Automatic" if action['automatic'] else "👤 Manual"
                            st.markdown(f"**{action['type'].upper()}** {auto}")
                            st.text(f"  → {action['description']}")
                    
                    st.markdown('<div class="section-header">4️⃣ Post Validation & Preview</div>', unsafe_allow_html=True)
                    
                    visualization = data['visualization']
                    
                    if visualization['valid']:
                        st.success("✅ Post structure is valid")
                        
                        st.markdown("**HTML Preview:**")
                        show_preview(visualization['full_html_page'])
                        
                        with st.expander("📚 Available Enhancements (10+ options)"):
                            for i, enhancement in enumerate(visualization['enhancements'], 1):
                                st.markdown(f"**{i}. {enhancement['description']}**")
                                st.code(f"Syntax: {enhancement['syntax']}")
                                st.caption(f"Example: {enhancement['example']}")
                                st.markdown("---")
                    
                    else:
                        st.error("❌ Post structure is invalid")
                
                else:
                    st.error(f"Error: {result['error']}")
            
            elif mode == "Preprocessing Only":
                result = c.process_single_post(post_text)
                
                if result['success']:
                    data = result['data']
                    
                    st.markdown('<div class="section-header">Preprocessing Results</div>', unsafe_allow_html=True)
                    
                    col1, col2, col3, col4 = st.columns(4)
                    with col1:
                        st.metric("Mentions", data['stats']['mention_count'])
                    with col2:
                        st.metric("Hashtags", data['stats']['hashtag_count'])
                    with col3:
                        st.metric("URLs", data['stats']['url_count'])
                    with col4:
                        st.metric("Emojis", data['stats']['emoji_count'])
                    
                    st.json(data)
                else:
                    st.error(f"Error: {result['error']}")
            
            elif mode == "Moderation Only":
                result = c.moderate_post(post_text)
                
                if result['success']:
                    data = result['data']
                    
                    st.markdown('<div class="section-header">Moderation Results</div>', unsafe_allow_html=True)
                    
                    category = data['category']
                    
                    if category == 'safe':
                        st.markdown('<div class="category-safe">✅ SAFE</div>', unsafe_allow_html=True)
                    elif category == 'needs_review':
                        st.markdown('<div class="category-needs-review">⚠️ NEEDS REVIEW</div>', unsafe_allow_html=True)
                    else:
                        st.markdown('<div class="category-violation">🚫 VIOLATION</div>', unsafe_allow_html=True)
                    
                    if data['violations']:
                        st.warning(f"**Violations:** {len(data['violations'])}")
                        for violation in data['violations']:
                            st.text(f"• {violation}")
                    else:
                        st.success("No violations detected")
                else:
                    st.error(f"Error: {result['error']}")
            
            elif mode == "Validation Only":
                transform_result = c.transform_post(post_text)
                
                if transform_result['success']:
                    transformed_text = transform_result['data']['transformed_text']
                    
                    result = c.validate_and_visualize_post(post_text, display_text=transformed_text)
                    
                    if result['success']:
                        data = result['data']
                        
                        st.markdown('<div class="section-header">Validation Results</div>', unsafe_allow_html=True)
                        
                        if data['valid']:
                            st.success("✅ Post structure is valid")
                            
                            st.markdown("**Preview:**")
                            show_preview(data['full_html_page'])
                            
                            with st.expander("Available Enhancements"):
                                for enhancement in data['enhancements']:
                                    st.markdown(f"**{enhancement['description']}**")
                                    st.code(f"{enhancement['syntax']}")
                                    st.caption(enhancement['example'])
                        else:
                            st.error("❌ Invalid structure")
                    else:
                        st.error(f"Error: {result['error']}")
                else:
                    st.error(f"Error: {transform_result['error']}")
        
        except Exception as e:
            st.error(f"❌ Error: {str(e)}")
            st.code(f"Details: {type(e).__name__}")

elif analyze_button and not post_text:
    st.warning("Please enter a post to analyze")

st.markdown("---")
st.markdown("""<div style='text-align: center; color: #7f8c8d;'><small>Formal Language Theory Project | DFA • FST • CFG • Regex</small></div>""", unsafe_allow_html=True)