# 🧪 Automated Contact Angle Measurement Tool

A high-precision Python tool for measuring the **Sessile Drop** contact angle from side-view images. Designed for surface science research, this tool is optimized to handle both hydrophilic (< 90°) and hydrophobic (> 90°) surfaces, making it ideal for characterizing substrates like **PDMS, APTES, or Teflon**.

---

## 🌟 Key Features

* **Ultra-Local Tangent Detection**: Uses a weighted 12-point sampling window to capture the "true" take-off angle, avoiding the common error of underestimating 90°+ angles.
* **Noise Suppression**: Implements **Bilateral Filtering** to eliminate internal specular reflections (noise inside the drop) while preserving a razor-sharp interface.
* **Publication-Quality Visuals**: 
    * High-contrast **Black Background** mode.
    * Interfacial tension vectors ($\gamma_{LV}, \gamma_{SL}, \gamma_{SV}$) rendered with LaTeX labels.
    * Coordinate grids and sub-pixel scaling for precise spatial reference.
* **Hydrophobic Optimization**: Advanced quadrant logic using `math.atan2` to accurately detect obtuse angles without "flipping" vectors.

---

## 🛠 Prerequisites

Ensure you have Python 3.x installed. You will need the following libraries:

```bash
pip install opencv-python numpy matplotlib
