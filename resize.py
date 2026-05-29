from PIL import Image
import matplotlib.pyplot as plt
import cv2


# path to your Europa .png here
file = r'C:\Users\nickh\Desktop\Europa_3_Data\Optical_Info\Europa_3_Optical.png'

# Target output size (matching your LBT cube)
TARGET_W = 67
TARGET_H = 63
TARGET_EUROPA_DIAMETER = 25  # pixels in final image


def get_europa_geometry(image_path):
    # 1. Load image and convert to grayscale
    img = cv2.imread(image_path)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # 2. Thresholding: Isolate the bright moon from the dark background.
    # Any pixel with a brightness > 50 becomes pure white (255), else black (0).
    _, mask = cv2.threshold(gray, 50, 255, cv2.THRESH_BINARY)

    # 3. Find the contours (boundaries) of the white shape
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    if not contours:
        raise ValueError("Could not detect any bright objects in the image.")

    # 4. Assume the largest contour is Europa
    largest_contour = max(contours, key=cv2.contourArea)

    # 5. Fit a Minimum Enclosing Circle.
    # This algorithm computes the smallest circle that contains all points
    # in the contour set, returning the center coordinates and radius.
    ((x_center, y_center), radius) = cv2.minEnclosingCircle(largest_contour)
    
    diameter = radius * 2

    print(f"Center (x, y): ({x_center:.1f}, {y_center:.1f})")
    print(f"Diameter: {diameter:.1f} pixels")

    # 6. Visual verification
    # Draws a green circle around the detected disk so you can verify accuracy
    cv2.circle(img, (int(x_center), int(y_center)), int(radius), (0, 255, 0), 2)
    cv2.imshow('Europa Detection - Press any key to close', img)

    #!!! Press "1" to continue the script (green circle is good) or anything else to exit
    key = cv2.waitKey(0)
    if key == ord('1'):
        cv2.destroyAllWindows()
        return diameter, x_center, y_center
        #continue w script
    else:
        cv2.destroyAllWindows()
        print("Exiting")
        exit()


europa_diameter_px, europa_center_x, europa_center_y = get_europa_geometry(file)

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
