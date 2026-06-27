from PIL import Image, ImageDraw, ImageFont, ImageOps
import matplotlib.pyplot as plt
import cv2
from astropy.io import fits
import numpy as np
import os

def main():
    src_file = r'D:\Europa_1_Optical.png'
    cube_file = r'D:\Europa_1_Data\Europa_xyln_derot.fits' 
    #77, 358, 62, 62 - 3um absorption at slice 011 2.9 to 3.1 average 008 to 012 of reg cube
    # so slice 3 for 3um absorption or slices 0 to 4
    output_name = "Europa_1_comparison.png"
    output_path = os.path.join(r'D:\testing', output_name)


    do_draw_grid = 1


    diam, x, y = get_europa_geometry(src_file)
    do_scale_and_comparison(src_file, output_path, cube_file, diam, x, y, do_draw_grid)
    #do_scale(src_file, output_path, diam, x, y, do_draw_grid)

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

    # find where Europa's center ended up after scaling
    center_x_scaled = round(e_cent_x * scale)
    center_y_scaled = round(e_cent_y * scale)

    # calculate the high-def square crop boundaries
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
    draw = ImageDraw.Draw(img_cropped)

    # Grid drawing
    if do_draw_grid:
        grid_cells = 62
        step = high_def_square / grid_cells

        for i in range(1, grid_cells): # 61 lines for 62 even col and rows
            xy_pos = i*step 
            # Vertical line
            draw.line([(xy_pos, 0), (xy_pos, high_def_square)], fill=(180, 50, 50), width=1)
            # Horizontal line
            draw.line([(0, xy_pos), (high_def_square, xy_pos)], fill=(180, 50, 50), width=1)

    # title
    try:
        font = ImageFont.truetype("arial.ttf",60)
    except IOError:
        font = ImageFont.load_default()
    title = "Europa -- Optical"
    text_bbox = draw.textbbox((0,0), title, font=font)
    text_width = text_bbox[2] - text_bbox[0]
    x_centered = ((high_def_square)-text_width)/2
    draw.text((x_centered, 20), title, fill=(255,255,255), font=font)

    # Step 5 -- Save directly to disk, bypassing the window manager entirely
    img_cropped.save(output_path)
    print(f"Saved to disk: {output_path}")



def do_scale_and_comparison(src_file, output_path, cube_file, e_diam_px, e_cent_x, e_cent_y, do_draw_grid):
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

    # find where Europa's center ended up after scaling
    center_x_scaled = round(e_cent_x * scale)
    center_y_scaled = round(e_cent_y * scale)

    # calculate the high-def square crop boundaries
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
            draw.line([(xy_pos, 0), (xy_pos, high_def_square)], fill=(180, 50, 50), width=1)
            # Horizontal line
            draw.line([(0, xy_pos), (high_def_square, xy_pos)], fill=(180, 50, 50), width=1)

    fits_data = fits.getdata(cube_file)
    print(f"Data cube shape: {fits_data.shape}")

    spectral_range = fits_data[0:5, :,:,:]
    collapsed_slice = np.median(spectral_range, axis=(0,1)) # median of wavelength AND frame axes
    # math will be done with the 'collapsed_slice' variable but PIL can only display in 8 bit range
    vmin, vmax = np.nanpercentile(collapsed_slice, (1,99)) # ignore top and bottom 1% of brightest and darkest pixels
    fits_norm = np.clip((collapsed_slice - vmin) / (vmax-vmin), 0, 1)
    fits_8bit = (fits_norm * 255).astype(np.uint8)

    fits_img = Image.fromarray(fits_8bit, mode ='L')

    # scale 62x62 fits to 992x992 using nearest neighbor
    fits_scaled = fits_img.resize((high_def_square, high_def_square), resample=Image.NEAREST)
    fits_scaled_colorized = ImageOps.colorize(fits_scaled, black = (0,0,0), white = (255,255,255))

    # blank canvas
    combined_img = Image.new("RGB", (high_def_square*2, high_def_square), (0,0,0))
    
    # fits image
    combined_img.paste(fits_scaled_colorized, (0,0))
    combined_img.paste(img_cropped, (high_def_square, 0))
    
    if do_draw_grid:
        draw = ImageDraw.Draw(combined_img)
        grid_cells = 62
        step = high_def_square / grid_cells
        for i in range(1, grid_cells): # 61 lines for 62 even col and rows
            xy_pos = i*step 
            # Vertical line
            draw.line([(xy_pos, 0), (xy_pos, high_def_square)], fill=(180, 50, 50), width=1)
            # Horizontal line
            draw.line([(0, xy_pos), (high_def_square, xy_pos)], fill=(180, 50, 50), width=1)
    
    center_x = high_def_square/2
    center_y = high_def_square/2
    radius = target_diam / 2

    draw = ImageDraw.Draw(combined_img)
    bbox = [center_x - radius, center_y - radius, center_x + radius, center_y + radius]
    draw.ellipse(bbox, outline = (0,255,0), width=3)

    # titles
    try:
        font = ImageFont.truetype("arial.ttf",60)
    except IOError:
        font = ImageFont.load_default()
    title = "Europa -- Optical vs 2.9 to 3.1um Comparison"
    text_bbox = draw.textbbox((0,0), title, font=font)
    text_width = text_bbox[2] - text_bbox[0]
    x_centered = ((high_def_square*2)-text_width)/2
    draw.text((x_centered, 20), title, fill=(255,255,255), font=font)


    combined_img.save(output_path)
    print(f"Saved comparison to disk: {output_path}")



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
