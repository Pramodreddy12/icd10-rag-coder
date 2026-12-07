"""Stage 6: Streamlit front end. Paste a note -> codes with evidence highlighted.

Run (with the API already running on port 8000):
    uv run streamlit run ui/app.py

The UI only talks to the API over HTTP; it never imports the pipeline. So it
stays light (no torch, no database driver) and could run on a different machine
from the API: set API_URL to point at it.
"""

import html
import os
import re

import httpx
import streamlit as st

API_URL = os.environ.get("API_URL", "http://localhost:8000")
TIMEOUT_S = 600  # a local LLM on a laptop GPU can take a while

# Synthetic examples written for the demo (not from the eval set).
EXAMPLES = {
    "(type your own)": "",
    "Diabetes + hypertension": "62M with T2DM, A1c 9.1 today, blood sugars running high at home. "
    "Also HTN, on lisinopril. No chest pain, denies vision changes.",
    "Ankle injury": "24F rolled her left ankle playing basketball yesterday. Swelling over the lateral "
    "ankle, X-ray negative for fracture. Left ankle sprain. Initial visit.",
    "Heart failure + CKD": "78F with hypertension, CKD stage 3a and chronic diastolic heart failure, "
    "here for follow-up. Mild ankle edema. Continue furosemide.",
    "Ruled-out condition": "35M with cough and fever for 3 days. CXR clear, pneumonia ruled out. "
    "Acute bronchitis. Supportive care.",
}


def highlight(note: str, evidences: list[str]) -> str:
    """Return the note as HTML with every evidence piece wrapped in <mark>.

    Evidence can be several quotes joined with "..." (see pipeline._evidence_in_note),
    so split it the same way and mark each piece.
    """
    pieces = set()
    for ev in evidences:
        pieces |= {p.strip() for p in re.split(r"\.\.\.|…|[.;,]", ev) if len(p.strip()) > 2}
    out = html.escape(note)  # escape first: the note is user input, never inject it as HTML
    for p in sorted(pieces, key=len, reverse=True):  # longest first, so short pieces don't split long ones
        out = re.sub(re.escape(html.escape(p)), lambda m: f"<mark>{m.group(0)}</mark>", out, flags=re.I)
    return out


st.set_page_config(page_title="ICD-10-CM Coding Assistant", page_icon="🩺", layout="wide")
st.title("ICD-10-CM Coding Assistant")
st.caption("Suggests diagnosis codes with evidence from the note, or abstains. "
           "**Synthetic notes only** — do not paste real patient data.")

with st.sidebar:
    st.header("Settings")
    n_candidates = st.slider("Candidates per condition", 1, 20, 5,
                             help="5 scored best in the end-to-end eval.")
    use_reranker = st.checkbox("Use reranker (slower)", value=False)
    try:
        h = httpx.get(f"{API_URL}/health", timeout=10).json()
        st.success(f"API ok · database {h['database']} · model `{h['model']}`")
    except httpx.HTTPError:
        st.error(f"API not reachable at {API_URL}. Start it with:\n\n"
                 "`uv run uvicorn icd10_coder.api:app --port 8000`")

example = st.selectbox("Example note", list(EXAMPLES))
note = st.text_area("Clinical note", value=EXAMPLES[example], height=160)

if st.button("Suggest codes", type="primary", disabled=not note.strip()):
    with st.spinner("Extracting conditions, searching codes, asking the LLM..."):
        try:
            r = httpx.post(f"{API_URL}/code", timeout=TIMEOUT_S, json={
                "note": note, "n_candidates": n_candidates, "use_reranker": use_reranker})
        except httpx.HTTPError as e:
            st.error(f"Request failed: {e}")
            st.stop()
    if r.status_code != 200:
        st.error(f"API error {r.status_code}: {r.json().get('detail', r.text)}")
        st.stop()
    res = r.json()

    st.subheader("Suggested codes")
    if res["codes"]:
        st.dataframe(
            [{"Code": c["code"], "Description": c["description"],
              "Evidence": c["evidence"], "For": c["concept"]} for c in res["codes"]],
            hide_index=True, use_container_width=True,
        )
    else:
        st.info("No codes suggested.")

    st.markdown("**Evidence in the note**")
    st.markdown(
        f"<div style='line-height:1.7'>{highlight(note, [c['evidence'] for c in res['codes']])}</div>",
        unsafe_allow_html=True,
    )

    if res["abstentions"]:
        st.subheader("Abstained (no confident code)")
        for a in res["abstentions"]:
            st.markdown(f"- **{a['concept']}**: {a['reason']}")

    with st.expander(f"Details · {res['seconds']} s · model {res['model']}"):
        st.markdown("**Conditions found:** " + (", ".join(res["concepts"]) or "none"))
        if res["rejected"]:
            st.markdown("**Blocked by the validator** (the LLM's output broke a rule):")
            for x in res["rejected"]:
                st.markdown(f"- `{x['item']}`: {x['reason']}")
        else:
            st.markdown("Nothing was blocked by the validator.")
