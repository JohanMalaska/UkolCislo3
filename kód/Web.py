import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator
from fpdf import FPDF  # Import knihovny pro generování PDF

# Funkce pro vykreslení bodů na kruhu
def draw_circle(center, radius, num_points, color, unit):
    # Vytvoření bodů na kruhu
    angles = np.linspace(0, 2 * np.pi, num_points, endpoint=False)
    x = center[0] + radius * np.cos(angles)
    y = center[1] + radius * np.sin(angles)
    
    # Vytvoření grafu
    fig, ax = plt.subplots()
    ax.scatter(x, y, color=color)
    ax.set_aspect('equal', 'box')  # Udržet kruh proporciální
    
    # Nastavení os a přidání číselných hodnot
    ax.set_xlim(center[0] - radius - 1, center[0] + radius + 1)
    ax.set_ylim(center[1] - radius - 1, center[1] + radius + 1)
    ax.set_title(f'Body na kruhu s poloměrem {radius} {unit} a {num_points} body')
    ax.xaxis.set_major_locator(MaxNLocator(integer=True))
    ax.yaxis.set_major_locator(MaxNLocator(integer=True))
    
    # Osy s jednotkami
    ax.set_xlabel(f"X ({unit})")
    ax.set_ylabel(f"Y ({unit})")

    # Ukázání grafu
    st.pyplot(fig)

# Funkce pro generování PDF
def generate_pdf(center, radius, num_points, color, unit):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font('Arial', 'B', 16)
    
    # Titulní stránka
    pdf.cell(200, 10, txt="Parametry úlohy a graf", ln=True, align='C')
    pdf.ln(10)
    
    # Parametry úlohy
    pdf.set_font('Arial', '', 12)
    pdf.cell(200, 10, txt=f"Střed kruhu: ({center[0]}, {center[1]})", ln=True)
    pdf.cell(200, 10, txt=f"Poloměr: {radius} {unit}", ln=True)
    pdf.cell(200, 10, txt=f"Počet bodů: {num_points}", ln=True)
    pdf.cell(200, 10, txt=f"Barva bodů: {color}", ln=True)
    pdf.cell(200, 10, txt=f"Jednotky: {unit}", ln=True)
    
    # Informace o autorovi
    pdf.ln(10)
    pdf.set_font('Arial', 'I', 10)
    pdf.cell(200, 10, txt="Autor: Jan Malaska", ln=True)
    pdf.cell(200, 10, txt="Kontakt: 277509@vutbr.cz", ln=True)
    
    # Uložení PDF souboru
    pdf_output_path = "/tmp/kruh_parametry.pdf"  # Cesta pro uložení PDF
    pdf.output(pdf_output_path)
    
    return pdf_output_path

# Hlavní stránka aplikace
def main_page():
    st.title("Hlavní stránka aplikace")
    st.write("Toto je hlavní stránka. Zvolte z menu vlevo jednu z možností.")
    st.write("Pro vykreslení bodů na kruhu klikněte na 'Vykreslit kruh' v menu vlevo.")

# Funkce pro stránku vykreslování bodů na kruhu
def circle_page():
    st.title("Vykreslení bodů na kruhu")
    
    # Zadání vstupních hodnot
    center_x = st.number_input("X souřadnice středu", value=0)
    center_y = st.number_input("Y souřadnice středu", value=0)
    radius = st.number_input("Poloměr kruhu", min_value=1, value=5)
    num_points = st.number_input("Počet bodů na kruhu", min_value=3, value=10)
    color = st.color_picker("Barva bodů", value='#FF6347')
    unit = st.selectbox("Jednotky", ['m', 'cm', 'km'])
    
    # Když uživatel klikne na tlačítko, vykreslíme kruh
    if st.button('Vykreslit body'):
        center = (center_x, center_y)
        draw_circle(center, radius, num_points, color, unit)

# Funkce pro stránku exportu do PDF
def export_pdf_page():
    st.title("Export do PDF")
    
    # Zadání vstupních hodnot pro PDF
    center_x = st.number_input("X souřadnice středu", value=0)
    center_y = st.number_input("Y souřadnice středu", value=0)
    radius = st.number_input("Poloměr kruhu", min_value=1, value=5)
    num_points = st.number_input("Počet bodů na kruhu", min_value=3, value=10)
    color = st.color_picker("Barva bodů", value='#FF6347')
    unit = st.selectbox("Jednotky", ['m', 'cm', 'km'])
    
    # Generování PDF po zadání hodnot
    if st.button('Vygenerovat PDF'):
        center = (center_x, center_y)
        pdf_file = generate_pdf(center, radius, num_points, color, unit)
        
        # Poskytujeme uživateli možnost stáhnout PDF
        st.download_button(
            label="Stáhnout PDF",
            data=open(pdf_file, "rb").read(),
            file_name="kruh_parametry.pdf",
            mime="application/pdf"
        )

# Stránka s informacemi o mně a použitých technologiích
def about_page():
    st.title("O mně a použitých technologiích")
    st.write("""    
        Tato aplikace byla vytvořena pro účely demonstrace interaktivního vykreslování geometrických tvarů pomocí Streamlit a Matplotlib.
        Aplikace používá následující technologie:
        - **Streamlit**: Pro vytváření interaktivního webového rozhraní.
        - **Matplotlib**: Pro vykreslování grafů a geometrických tvarů.
        - **NumPy**: Pro matematické výpočty a generování bodů na kruhu.
        - **FPDF**: Knihovna pro generování PDF souborů, která umožňuje uživatelům stáhnout PDF s parametry úlohy, grafem a kontaktními informacemi.
    """)
    st.write("Autor: Jan Malaska")
    st.write("Kontakt: 277509@vutbr.cz")
    st.write("""
        Funkce **Export do PDF**: 
        Tato aplikace umožňuje uživatelům vygenerovat PDF soubor, který obsahuje parametry úlohy (střed, poloměr, počet bodů, barvu a jednotky), graf s body na kruhu, a informace o autorovi aplikace (Jan Malaska). Po vykreslení kruhu můžete kliknout na tlačítko **Stáhnout PDF**, které vám umožní stáhnout soubor s těmito informacemi.
    """)

# Hlavní aplikace s navigací
def app():
    # Sidebar pro navigaci mezi stránkami
    st.sidebar.title("Navigace")
    page = st.sidebar.radio("Vyberte stránku:", ("Hlavní stránka", "Vykreslit kruh", "Export do PDF", "O mně"))
    
    if page == "Hlavní stránka":
        main_page()
    elif page == "Vykreslit kruh":
        circle_page()
    elif page == "Export do PDF":
        export_pdf_page()
    elif page == "O mně":
        about_page()

# Spuštění aplikace
if __name__ == "__main__":
    app()
