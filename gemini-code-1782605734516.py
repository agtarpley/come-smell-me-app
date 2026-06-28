import streamlit as st
import pandas as pd

# 1. Page Configuration (Optimized for Mobile Screens)
st.set_page_config(
    page_title="Come Smell Me! Scent Finder",
    page_icon="✨",
    layout="centered"
)

# Custom CSS to make it sleek and mobile-friendly
st.markdown("""
    <style>
    .main-title { font-size: 2.2rem; font-weight: 700; text-align: center; color: #1E1E1E; margin-bottom: 5px; }
    .subtitle { font-size: 1rem; text-align: center; color: #666; margin-bottom: 25px; }
    .card { background-color: #f9f9f9; padding: 15px; border-radius: 10px; margin-bottom: 15px; border-left: 5px solid #D4AF37; }
    .note-heading { font-weight: bold; color: #333; }
    .shop-btn { display: inline-block; background-color: #000000; color: white !important; padding: 10px 20px; text-decoration: none; border-radius: 5px; font-weight: bold; text-align: center; margin-top: 10px; }
    </style>
""", unsafe_allow_html=True)

# 2. Dynamic Banner Image (Change the URL below whenever you have a new ad)
AD_IMAGE_URL = "https://images.unsplash.com/photo-1541643600914-78b084683601?auto=format&fit=crop&w=600&q=80" 

st.image(AD_IMAGE_URL, use_column_width=True, caption="✨ Current Special: Explore Our Exquisite Body Oils & Sprays ✨")

st.markdown('<div class="main-title">Come Smell Me!</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Find your perfect signature scent profile</div>', unsafe_allow_html=True)

# 3. Load the Inventory Database
@st.cache_data
def load_data():
    # In production, replace this with your actual CSV path or Google Sheets URL
    try:
        df = pd.read_csv("Come Smell Me Scent Inventory List - Sheet1.csv")
    except FileNotFoundError:
        # Fallback dummy data for initial setup preview
        data = [
            {"Craft#": "310", "Product Name/Smells Like": "BLEU DE CHANEL", "Gender": "Male Dom", "Top Notes": "Grapefruit, Lemon, Mint, Pink Pepper", "Heart Notes": "Ginger, Nutmeg, Jasmine", "Base Notes": "Incense, Vetiver, Sandalwood, Cedar", "Type": "EDP, Body Oil"},
            {"Craft#": "649", "Product Name/Smells Like": "BACCARAT ROUGE 540", "Gender": "Universal", "Top Notes": "Saffron, Jasmine", "Heart Notes": "Amberwood, Ambergris", "Base Notes": "Fir Resin & Cedar", "Type": "Body Spray"},
            {"Craft#": "607", "Product Name/Smells Like": "VANILLA BEAN", "Gender": "Universal", "Top Notes": "Whipped Cream, Lime, Bergamot", "Heart Notes": "Rich Vanilla Bean, Caramel, Chocolate", "Base Notes": "Vanilla Absolute, Soft Musk", "Type": "EDT"}
        ]
        df = pd.DataFrame(data)
    return df

df = load_data()

# 4. Search Interface
search_query = st.text_input("🔍 Search by name, style, or ingredient (e.g., 'Vanilla', 'Oud', 'Chanel'):", "").strip()

# Helper function to estimate performance based on formulation type
def estimate_performance(row):
    perf_type = str(row['Type']).lower()
    base_notes = str(row['Base Notes']).lower()
    
    # Longevity defaults
    if "body oil" in perf_type or "pure oil" in perf_type:
        longevity = "🏆 **Exceptional (8–12+ hours)**: Oils sit close to the skin and do not evaporate quickly, offering a rich, prolonged wear."
        projection = "💨 **Intimate to Moderate**: Creates a personal scent bubble that radiates beautifully with your body heat."
    elif "edp" in perf_type:
        longevity = "⏳ **Long-Lasting (6–8 hours)**: Higher concentration of fragrance oils gives excellent staying power."
        projection = "📣 **Strong**: Noticeable trail that fills your immediate space."
    elif "edt" in perf_type:
        longevity = "⏱️ **Moderate (4–6 hours)**: Perfect for daytime or refreshing applications."
        projection = "👋 **Moderate**: Greets people within arm's reach easily."
    else:
        longevity = "⏱️ **Light (2–4 hours)**: Subtle and refreshing."
        projection = "🍃 **Subtle**: Delicate and clean."
        
    # Accord summary generator
    accords = []
    if any(w in base_notes or "musk" in str(row['Top Notes']).lower() for w in ["musk", "ambergris", "cetalox"]): accords.append("Musky/Skin-warmth")
    if any(w in base_notes for w in ["vanilla", "chocolate", "caramel", "praline", "cacao"]): accords.append("Gourmand/Sweet")
    if any(w in base_notes for w in ["cedar", "sandalwood", "oud", "patchouli", "oakmoss", "birch"]): accords.append("Woody/Earthy")
    if "amber" in base_notes or "benzoin" in base_notes or "incense" in base_notes: accords.append("Amber/Oriental/Resinous")
    
    accord_str = ", ".join(accords) if accords else "Balanced Profile"
    return accord_str, projection, longevity

# 5. Filter and Display Results
if search_query:
    # Search across product names, top, heart, and base notes
    filtered_df = df[
        df['Product Name/Smells Like'].str.contains(search_query, case=False, na=False) |
        df['Top Notes'].str.contains(search_query, case=False, na=False) |
        df['Heart Notes'].str.contains(search_query, case=False, na=False) |
        df['Base Notes'].str.contains(search_query, case=False, na=False)
    ]
    
    if not filtered_df.empty:
        st.success(f"Found {len(filtered_df)} matches for '{search_query}':")
        
        for idx, row in filtered_df.iterrows():
            accord, projection, longevity = estimate_performance(row)
            
            # Formatting for small screen scannability
            with st.container():
                st.markdown(f"### Craft #{row['Craft#']} — {row['Product Name/Smells Like']}")
                st.markdown(f"**Target/Style:** {row['Gender']} | **Formulation Available:** {row['Type']}")
                
                # Scent Architecture
                st.markdown(f"""
                <div class="card">
                    <p><span class="note-heading">🌤️ Top Notes (First Impression):</span> {row['Top Notes']}</p>
                    <p><span class="note-heading">❤️ Heart Notes (The Soul):</span> {row['Heart Notes']}</p>
                    <p><span class="note-heading">🪵 Base Notes (The Lasting Footprint):</span> {row['Base Notes']}</p>
                </div>
                """, unsafe_allow_html=True)
                
                # Educational AI Analysis Section
                st.markdown("#### 🧠 AI Scent Profile Analysis")
                st.markdown(f"**Element Accords:** {accord}")
                st.markdown(f"**Projection (Sillage):** {projection}")
                st.markdown(f"**Longevity on Body:** {longevity}")
                
                # Direct Call to Action Link
                st.markdown(f'<a href="https://aaron-tarpley.square.site/" target="_blank" class="shop-btn">🛒 Buy This Scent Online</a>', unsafe_allow_html=True)
                st.markdown("---")
    else:
        st.warning("No matching fragrances found. Try searching for broader keywords like 'Musk', 'Vanilla', 'Bergamot', or 'Oud'.")
else:
    # Welcome State / No search query entered yet
    st.info("💡 **Tip:** Type an ingredient like 'Rose', a vibe like 'Universal', or a direct brand name above to instantly decode how it wears!")