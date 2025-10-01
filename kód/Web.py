import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

# Funkce pro vykreslení bodů na kruhu
def draw_circle(center, radius, num_points, color):
    # Vytvoření bodů na kruhu
    angles = np.linspace(0, 2 * np.pi, num_points, endpoint=False)
    x = center[0] + radius * np.cos(angles)
    y = center[1] + radius * np.sin(angles)
    
    # Vytvoření grafu
    fig, ax = plt.subplots()
    ax.scatter(x, y, color=color)
    ax.set_aspect('equal', 'box')  # Udržet kruh proporciální
    ax.set_xlim(center[0] - radius - 1, center[0] + radius + 1)
    ax.set_ylim(center[1] - radius - 1, center[1] + radius + 1)
    ax.set_title(f'Body na kruhu s poloměrem {radius} a {num_points} body')

    # Ukázání grafu
    st.pyplot(fig)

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
    
    # Když uživatel klikne na tlačítko, vykreslíme kruh
    if st.button('Vykreslit body'):
        center = (center_x, center_y)
        draw_circle(center, radius, num_points, color)

# Hlavní aplikace s navigací
def app():
    # Sidebar pro navigaci mezi stránkami
    st.sidebar.title("Navigace")
    page = st.sidebar.radio("Vyberte stránku:", ("Hlavní stránka", "Vykreslit kruh"))
    
    if page == "Hlavní stránka":
        main_page()
    elif page == "Vykreslit kruh":
        circle_page()

# Spuštění aplikace
if __name__ == "__main__":
    app()
