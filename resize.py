from PIL import Image, ImageDraw
import matplotlib.pyplot as plt
import cv2

def main():
    src_file = r'D:\source.png'
    output_path = r'D:\output.png'

    do_draw_grid = 0

    diam, x, y = get_europa_geometry(src_file)
    do_scale(src_file, output_path,diam,x,y, do_draw_grid)


def do_scale(src_file, output_path, e_diam_px, e_cent_x, e_cent_y, do_draw_grid):
    cv2.waitKey(1)
    # Target output size (matching your LBT cube)
    high_def_square = 992 #  box size
    europa_diam_ratio = 25 / 62  # diameter in pixels divided by length of one side of box
    target_diam = high_def_square * europa_diam_ratio

    scale = target_diam / e_diam_px
    print(f"scale factor: {scale:.4f}")

    img = Image.open(src_file).convert("RGB")
    src_w, src_h = img.size

    new_w = round(src_w * scale)
    new_h = round(src_h * scale)
    img_scaled = img.resize((new_w, new_h), resample=Image.LANCZOS)

    # Step 3 -- find where Europa's center ended up after scaling
    center_x_scaled = round(e_cent_x * scale)
    center_y_scaled = round(e_cent_y * scale)

    # Step 4 -- calculate the high-def square crop boundaries
    half_size = high_def_square // 2
    left   = center_x_scaled - half_size
    top    = center_y_scaled - half_size
    right  = left + high_def_square
    bottom = top  + high_def_square

    # Create a pure black square canvas
    img_cropped = Image.new("RGB", (high_def_square, high_def_square), (0, 0, 0))
    
    # Calculate offset in case the crop box goes outside the actual image
    paste_x = max(0, -left)
    paste_y = max(0, -top)
    
    # Safely crop and paste
    src_crop = img_scaled.crop((max(0, left), max(0, top), min(new_w, right), min(new_h, bottom)))
    img_cropped.paste(src_crop, (paste_x, paste_y))

    # Grid drawing
    if do_draw_grid:
        draw = ImageDraw.Draw(img_cropped)
        grid_cells = 62
        step = high_def_square / grid_cells

        for i in range(1, grid_cells): # 61 lines for 62 even col and rows
            xy_pos = i*step 
            # Vertical line
            draw.line([(xy_pos, 0), (xy_pos, high_def_square)], fill="red", width=1)
            # Horizontal line
            draw.line([(0, xy_pos), (high_def_square, xy_pos)], fill="red", width=1)



    # Step 5 -- Save directly to disk, bypassing the window manager entirely
    img_cropped.save(output_path)
    print(f"Saved to disk: {output_path}")


def get_europa_geometry(image_path):
    # Load image and convert to grayscale
    img = cv2.imread(image_path)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Thresholding: Isolate the bright moon from the dark background.
    # Any pixel with a brightness > 50 becomes pure white (255), else black (0).
    _, mask = cv2.threshold(gray, 50, 255, cv2.THRESH_BINARY)

    # Find the contours of the white shape
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    if not contours:
        raise ValueError("Could not detect any bright objects in the image.")

    # Assume the largest contour is Europa
    largest_contour = max(contours, key=cv2.contourArea)

    # Fit a Minimum Enclosing Circle.
    # This algorithm computes the smallest circle that contains all points
    # in the contour set, returning the center coordinates and radius.
    ((x_center, y_center), radius) = cv2.minEnclosingCircle(largest_contour)
    
    diameter = radius * 2

    print(f"Center (x, y): ({x_center:.1f}, {y_center:.1f})")
    print(f"Diameter: {diameter:.1f} pixels")

    # Visual verification
    # Draws a green circle around the detected disk so you can verify accuracy
    cv2.circle(img, (int(x_center), int(y_center)), int(radius), (0, 255, 0), 2)
    cv2.imshow('Europa Detection - Press any key to close', img)

    #!!! Press "1" to continue the script (green circle is good) or anything else to exit
    key = cv2.waitKey(0)
    if key == ord('1'):
        cv2.destroyAllWindows()
        cv2.waitKey(1)
        return diameter, x_center, y_center
        #continue w script
    else:
        cv2.destroyAllWindows()
        cv2.waitKey(1)
        print("Exiting")
        exit()


if __name__ == "__main__":
    main()
