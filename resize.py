from PIL import Image
import matplotlib.pyplot as plt


# path to your Europa .png here
file = r'YOUR_FILE_HERE.png'

# Measure Europa's diameter in your source image (in pixels).
# use optical_screenshot_center_and_size.py
europa_diameter_px = 1088.6  # <-- CHANGE THIS

europa_center_x = 560.3    # <-- CHANGE THIS
europa_center_y = 558.3    # <-- CHANGE THIS
# ----------------------------------------

# Target output size (matching your LBT cube)
TARGET_W = 67
TARGET_H = 63
TARGET_EUROPA_DIAMETER = 25  # # <-- CHANGE THIS - pixels in final image

# Step 1 -- figure out the scale factor so Europa ends up 39px wide
scale = TARGET_EUROPA_DIAMETER / europa_diameter_px
print(f"Scale factor: {scale:.4f}")

# Step 2 -- scale the source image using nearest-neighbor (causes pixelation)
img = Image.open(file).convert("RGB")
src_w, src_h = img.size
print(f"Source image size: {src_w} x {src_h}")

new_w = round(src_w * scale)
new_h = round(src_h * scale)
img_scaled = img.resize((new_w, new_h), resample=Image.NEAREST)
print(f"Scaled image size: {new_w} x {new_h}")

# Step 3 -- find where Europa's center ended up after scaling
center_x_scaled = round(europa_center_x * scale)
center_y_scaled = round(europa_center_y * scale)

# Step 4 -- crop a 67x63 box centered on Europa
left   = center_x_scaled - TARGET_W // 2
top    = center_y_scaled - TARGET_H // 2
right  = left + TARGET_W
bottom = top  + TARGET_H

# If the crop goes outside the image, pad with black
img_cropped = Image.new("RGB", (TARGET_W, TARGET_H), (0, 0, 0))
paste_x = max(0, -left)
paste_y = max(0, -top)
src_crop = img_scaled.crop((max(0, left), max(0, top), min(new_w, right), min(new_h, bottom)))
img_cropped.paste(src_crop, (paste_x, paste_y))

# Pop up the result -- interpolation=none keeps it pixelated, no smooth blending
plt.figure(figsize=(5, 5))
plt.imshow(img_cropped, interpolation="none")
plt.title(f"Europa -- {TARGET_W} x {TARGET_H} px, Europa ~{TARGET_EUROPA_DIAMETER} px wide")
plt.axis("off")
plt.tight_layout()
plt.show()
