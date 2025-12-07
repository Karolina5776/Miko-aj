import streamlit as st
import matplotlib.pyplot as plt
import matplotlib.patches as patches

# Konfiguracja strony Streamlit
st.set_page_config(layout="centered", page_title="Święty Mikołaj w Streamlit")

def create_santa_figure():
    """Tworzy figurę Matplotlib ze Świętym Mikołajem."""
    fig, ax = plt.subplots(figsize=(7, 9))
    ax.set_xlim(-5, 5)
    ax.set_ylim(-5, 5)
    ax.set_aspect('equal', adjustable='box')
    ax.axis('off') # Ukrycie osi

    # Zmienne dla Z-ORDER
    Z_BODY = 1
    Z_HEAD = 5
    Z_BEARD = 6
    Z_FACE = 7
    Z_CAP = 8
    Z_PRESENTS = 1

    # --- 1. Korpus (Elipsa dla Mniejszej Kwadratowości) ---
    body = patches.Ellipse((0, -0.5), 3.5, 4.5, color='red', zorder=Z_BODY)
    ax.add_patch(body)
    belt = patches.Rectangle((-1.8, -1.8), 3.6, 0.5, color='black', zorder=Z_BODY + 1)
    ax.add_patch(belt)
    buckle = patches.Rectangle((-0.4, -1.7), 0.8, 0.3, color='gold', zorder=Z_BODY + 2)
    ax.add_patch(buckle)
    fur_bottom = patches.Ellipse((0, -2.5), 3.5, 0.5, color='white', zorder=Z_BODY + 2)
    ax.add_patch(fur_bottom)

    # --- 2. Głowa i Broda (Zachodząca na Twarz) ---
    head = patches.Circle((0, 1.2), 0.8, color='peachpuff', zorder=Z_HEAD)
    ax.add_patch(head)
    
    # Broda (Szersza Elipsa)
    beard = patches.Ellipse((0, 0.3), 3.5, 2.5, color='white', zorder=Z_BEARD)
    ax.add_patch(beard)

    # Twarz
    eye_left = patches.Circle((-0.3, 1.5), 0.1, color='black', zorder=Z_FACE)
    ax.add_patch(eye_left)
    eye_right = patches.Circle((0.3, 1.5), 0.1, color='black', zorder=Z_FACE)
    ax.add_patch(eye_right)
    nose = patches.Circle((0, 1.0), 0.1, color='red', zorder=Z_FACE)
    ax.add_patch(nose)

    # --- 3. Czapka ---
    cap_band = patches.Rectangle((-1.5, 1.8), 3, 0.4, color='white', zorder=Z_CAP)
    ax.add_patch(cap_band)
    cap_tri = patches.Polygon([(-1.5, 2), (1.5, 2), (0.5, 4)], closed=True, color='red', zorder=Z_CAP + 1)
    ax.add_patch(cap_tri)
    pompon = patches.Circle((0.5, 4), 0.3, color='white', zorder=Z_CAP + 2)
    ax.add_patch(pompon)

    # --- 4. Ręce (Wzdłuż Ciała) ---
    arm_width = 0.5
    arm_height = 2.0
    arm_left = patches.Rectangle((-1.9, -1.0), arm_width, arm_height, color='red', zorder=Z_BODY + 1)
    ax.add_patch(arm_left)
    glove_left = patches.Circle((-1.65, -1.0), 0.3, color='white', zorder=Z_BODY + 2)
    ax.add_patch(glove_left)

    arm_right = patches.Rectangle((1.4, -1.0), arm_width, arm_height, color='red', zorder=Z_BODY + 1)
    ax.add_patch(arm_right)
    glove_right = patches.Circle((1.65, -1.0), 0.3, color='white', zorder=Z_BODY + 2)
    ax.add_patch(glove_right)

    # Nogi i Buty
    leg_y = -3.0
    boot_height = 0.5
    boot_y = leg_y - boot_height

    leg_left = patches.Rectangle((-1.2, leg_y), 0.6, 1.0, color='red', zorder=Z_BODY)
    ax.add_patch(leg_left)
    leg_right = patches.Rectangle((0.6 - 0.6, leg_y), 0.6, 1.0, color='red', zorder=Z_BODY)
    ax.add_patch(leg_right)

    boot_left = patches.Rectangle((-1.4, boot_y), 0.8, boot_height, color='black', zorder=Z_BODY + 1)
    ax.add_patch(boot_left)
    boot_right = patches.Rectangle((0.6 - 0.8 + 0.2, boot_y), 0.8, boot_height, color='black', zorder=Z_BODY + 1)
    ax.add_patch(boot_right)

    # --- 5. Worek i Prezenty ---
    bag_x = 3.0
    bag_y = -2.5
    bag = patches.Rectangle((bag_x, bag_y), 1.5, 2.7, color='saddlebrown', zorder=Z_BODY)
    ax.add_patch(bag)
    bag_trim = patches.Rectangle((bag_x, bag_y + 2.7 - 0.3), 1.5, 0.3, color='white', zorder=Z_BODY + 1)
    ax.add_patch(bag_trim)

    # Prezenty
    gift_y_base = -4.0
    gift_x_start = 3.0
    
    # Prezent 1 (Czerwony)
    gift1 = patches.Rectangle((gift_x_start, gift_y_base), 1.0, 1.0, color='red', zorder=Z_PRESENTS + 1)
    ax.add_patch(gift1)
    ribbon1_v = patches.Rectangle((gift_x_start + 0.4, gift_y_base), 0.2, 1.0, color='gold', zorder=Z_PRESENTS + 2)
    ax.add_patch(ribbon1_v)
    ribbon1_h = patches.Rectangle((gift_x_start, gift_y_base + 0.4), 1.0, 0.2, color='gold', zorder=Z_PRESENTS + 2)
    ax.add_patch(ribbon1_h)

    # Prezent 2 (Zielony)
    gift2_x = gift_x_start + 1.1
    gift2 = patches.Rectangle((gift2_x, gift_y_base - 0.2), 1.2, 1.2, color='forestgreen', zorder=Z_PRESENTS + 1)
    ax.add_patch(gift2)
    ribbon2_v = patches.Rectangle((gift2_x + 0.5, gift_y_base - 0.2), 0.2, 1.2, color='silver', zorder=Z_PRESENTS + 2)
    ax.add_patch(ribbon2_v)
    ribbon2_h = patches.Rectangle((gift2_x, gift_y_base + 0.3), 1.2, 0.2, color='silver', zorder=Z_PRESENTS + 2)
    ax.add_patch(ribbon2_h)
    
    ax.set_title("Schematyczny Święty Mikołaj (Streamlit)", fontsize=12)
    return fig

# --- Główna funkcja Streamlit ---
def app():
    st.title("🎅 Wizualizacja Świętego Mikołaja")
    st.markdown("---")
    
    santa_fig = create_santa_figure()
    st.pyplot(santa_fig)

# --- Uruchomienie Aplikacji ---
if __name__ == "__main__":
    app()
