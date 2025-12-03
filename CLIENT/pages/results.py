# ==========================================================
# FILE: frontend/pages/results.py
# ==========================================================
"""
Objective:
    Display YOLO detection results, weather details, and AI-generated advice.

Flow:
    - Shows detected diseases + confidence
    - Displays annotated image
    - Displays summarized AI recommendation
    - Allows viewing full recommendation
"""

import streamlit as st
from utils import api_client


def render():
    """Render the Results Page to show YOLO results and AI analysis."""

    # ----------------------------------------------------------
    # 1️⃣ Ensure YOLO Results Exist
    # ----------------------------------------------------------
    if not st.session_state.get("yolo_result"):
        st.warning("⚠️ No detection results found. Please scan an image first.")
        return

    yolo_data = st.session_state["yolo_result"]
    detections = yolo_data.get("detections", [])
    annotated_image = yolo_data.get("annotated_image")
    message = yolo_data.get("message", "")

    st.title("🌿 AI Analysis Results")
    st.info(message or "Image processed successfully!")

    # ----------------------------------------------------------
    # 2️⃣ Display Annotated Image
    # ----------------------------------------------------------
    if annotated_image:
        st.image(annotated_image, caption="Detected Image", width="stretch")

    # ----------------------------------------------------------
    # 3️⃣ Display Detected Diseases
    # ----------------------------------------------------------
    if detections:
        st.subheader("🩺 Detected Diseases:")
        for det in detections:
            disease = det.get("disease", "Unknown")
            confidence = det.get("confidence", 0)
            st.markdown(f"- **{disease}** ({confidence:.2f}%)")
    else:
        st.warning("No diseases detected in the image.")

    st.markdown("---")

    # ----------------------------------------------------------
    # 4️⃣ AI Summary Recommendation
    # ----------------------------------------------------------
    if st.session_state.get("agentic_summary"):
        st.markdown(
            f"""
            <div style='padding:18px; border-radius:12px;
                        background-color:#E8F5E9; color:#1B5E20;
                        box-shadow: 0 2px 6px rgba(0,0,0,0.1);'>
                <h4>🌱 <b>AI Summary Recommendation:</b></h4>
                <p>{st.session_state['agentic_summary']}</p>
            </div>
            """,
            unsafe_allow_html=True
        )

    # ----------------------------------------------------------
    # 5️⃣ Full Recommendation (Expandable)
    # ----------------------------------------------------------
    with st.expander("🧾 View Full Recommendation"):
        st.write(st.session_state.get("agentic_full", "No full recommendation available."))
    
    # ----------------------------------------------------------
    # 6️⃣ Save to History Button
    # ----------------------------------------------------------
    from utils.api_client import save_history_to_backend

    if st.button("💾 Save This Result to History"):
        history_entry = {
            "filename": yolo_data.get("filename"),
            "annotated_image": annotated_image,
            "detections": detections,
            "weather": st.session_state.get("weather"),
            "summary": st.session_state.get("agentic_summary"),
            "full_recommendation": st.session_state.get("agentic_full")
        }

        success = save_history_to_backend(history_entry)

        if success:
            st.success("Saved to history!")
        else:
            st.error("Failed to save history.")


# Needed for standalone execution
if __name__ == "__main__":
    render()
