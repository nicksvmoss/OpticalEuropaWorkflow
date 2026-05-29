import cv2
#need to install OpenCV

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
    cv2.waitKey(0)
    cv2.destroyAllWindows()

if __name__ == "__main__":
    file_path  = r'YOUR_FILE.png'
    get_europa_geometry(file_path)
