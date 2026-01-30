import cv2
import numpy as np
import matplotlib.pyplot as plt
import math

def analyze_contact_angle_fixed(img_path):
    img = cv2.imread(img_path)
    if img is None:
        print("Image not found.")
        return
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    
    # Pre-processing
    smooth = cv2.bilateralFilter(gray, 5, 50, 50)
    _, thresh = cv2.threshold(smooth, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
      
    contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    if not contours: return
    cnt = max(contours, key=cv2.contourArea)
    points = cnt.reshape(-1, 2)
    
    # Baseline
    y_max = np.max(points[:, 1])
    baseline_y = y_max - 1 
    at_baseline = points[np.abs(points[:, 1] - baseline_y) < 2]
    if len(at_baseline) < 2: return
    left_x, right_x = np.min(at_baseline[:, 0]), np.max(at_baseline[:, 0])
    
    # Plotting
    fig, ax = plt.subplots(figsize=(10, 6), dpi=150)
    fig.patch.set_facecolor('black')
    ax.set_facecolor('black')
    ax.imshow(img_rgb)
    ax.grid(True, which='both', color='gray', linestyle=':', linewidth=0.5, alpha=0.3)
    ax.tick_params(axis='both', colors='white', labelsize=8)
    for spine in ax.spines.values(): spine.set_color('white')

    vector_color = '#1E90FF' 

    def draw_side_analysis(cx, cy, side='left'):
        dist = np.sqrt((points[:,0]-cx)**2 + (points[:,1]-cy)**2)
        valid_indices = [i for i in np.argsort(dist) if points[i, 1] < cy]
        sample = points[valid_indices[:12]] 
        [vx, vy, x0, y0] = cv2.fitLine(sample, cv2.DIST_L2, 0, 0.01, 0.01)
        vx, vy = vx[0], vy[0]

        if vy > 0:
            vx, vy = -vx, -vy
        if side == 'right' and vx < 0:
            vx = -vx
        elif side == 'left' and vx > 0:
            vx = -vx
        
        angle_rad = math.atan2(abs(vy), abs(vx))
        angle_deg = math.degrees(angle_rad)

        vec_len = 100
        ax.arrow(cx, cy, vx*vec_len, vy*vec_len, head_width=8, head_length=12, fc=vector_color, ec=vector_color, lw=1.5)
        
        if side == 'left':
            ax.text(cx + vx*vec_len - 10, cy + vy*vec_len - 10, r'$\gamma_{LV}$', color=vector_color, fontsize=8, ha='right')
            arc_angles = np.linspace(180, 180 - angle_deg, 30)
            ax.text(cx - 50, cy - 30, f"{angle_deg:.1f}°", color=vector_color, fontsize=8, fontweight='bold')
        else:
            ax.text(cx + vx*vec_len + 10, cy + vy*vec_len - 10, r'$\gamma_{LV}$', color=vector_color, fontsize=8, ha='left')
            arc_angles = np.linspace(0, angle_deg, 30)
            ax.text(cx + 30, cy - 30, f"{angle_deg:.1f}°", color=vector_color, fontsize=8, fontweight='bold')

        ax.plot(cx + 35 * np.cos(np.radians(arc_angles)), cy - 35 * np.sin(np.radians(arc_angles)), 
                color=vector_color, lw=1, ls='--')

        return angle_deg

    angL = draw_side_analysis(left_x, baseline_y, 'left')
    angR = draw_side_analysis(right_x, baseline_y, 'right')
    
    ax.axhline(baseline_y, color='white', linestyle='--', linewidth=0.8, alpha=0.5)
    
    res_text = f"Contact Angle Results\nL: {angL:.1f}° | R: {angR:.1f}°\nAvg: {(angL+angR)/2:.1f}°"
    ax.text(0.02, 0.96, res_text, transform=ax.transAxes, verticalalignment='top',
            bbox=dict(boxstyle='round,pad=0.5', facecolor='black', alpha=0.8, edgecolor='white', lw=0.5),
            color='white', fontsize=8, family='serif')

    plt.tight_layout()
    plt.savefig("Contact_Angle_Fixed_Right.png", bbox_inches='tight', dpi=150)
    plt.show()

# Run
analyze_contact_angle_fixed(r"C:\Users\ROHAN\Desktop\Water_droplet_surfaceangle\Images\PDMS APTES.png")