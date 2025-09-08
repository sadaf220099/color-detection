import cv2
import pandas as pd
from pathlib import Path
from tkinter import Tk, Canvas, Button, Label
from PIL import Image, ImageTk

# Global variables
clicked = False
r = g = b = x_pos = y_pos = 0

# Load color data
index = ["color", "color_name", "hex", "R", "G", "B"]
csv_path = Path(r'C:\Users\DEL\Desktop\Color-Detection-OpenCV-main\Color-Detection-OpenCV-main\colors.csv')
csv = pd.read_csv(csv_path, names=index, header=None)

# Function to calculate the closest color name
def get_color_name(R, G, B):
    minimum = 10000
    cname = "Unknown Color"
    for i in range(len(csv)):
        # Calculate color difference
        d = abs(R - int(csv.loc[i, "R"])) + abs(G - int(csv.loc[i, "G"])) + abs(B - int(csv.loc[i, "B"]))
        
        # Debug the distance calculation
        print(f"Comparing with: ({csv.loc[i, 'color_name']}) RGB=({csv.loc[i, 'R']}, {csv.loc[i, 'G']}, {csv.loc[i, 'B']}) - Distance: {d}")
        
        if d <= minimum:
            minimum = d
            cname = csv.loc[i, "color_name"]
    
    print(f"Detected color: {cname}")  # Print the detected color name
    return cname

# Function to open and display the image
def open_image():
    global img, photo
    img_path = r'C:\Users\DEL\Desktop\Color-Detection-OpenCV-main\Color-Detection-OpenCV-main\colorpic.jpg'
    img = cv2.imread(img_path)
    if img is None:
        print(f"Error: Unable to load image from {img_path}. Check the path.")
        return
    print("Image loaded successfully.")  # <-- Add this line
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)  # Convert to RGB for PIL
    image = Image.fromarray(img_rgb)
    photo = ImageTk.PhotoImage(image)
    canvas.create_image(0, 0, anchor="nw", image=photo)
    canvas.config(width=img_rgb.shape[1], height=img_rgb.shape[0])
    canvas.image = photo  # Prevent garbage collection

# Function to detect color on mouse click
def detect_color(event):
    global r, g, b, x_pos, y_pos, clicked
    canvas_x, canvas_y = event.x, event.y

    # Map canvas coordinates to image coordinates
    img_width, img_height = img.shape[1], img.shape[0]  # Image dimensions
    canvas_width, canvas_height = canvas.winfo_width(), canvas.winfo_height()  # Canvas dimensions

    # Adjust the position based on the scaling
    scale_x = img_width / canvas_width
    scale_y = img_height / canvas_height
    x_pos = int(canvas_x * scale_x)
    y_pos = int(canvas_y * scale_y)

    # Ensure coordinates are within bounds
    x_pos = min(max(x_pos, 0), img_width - 1)
    y_pos = min(max(y_pos, 0), img_height - 1)

    print(f"Clicked at: ({canvas_x}, {canvas_y}) -> Image coordinates: ({x_pos}, {y_pos})")
    
    # Get the BGR color at the clicked position and convert to RGB
    b, g, r = img[y_pos, x_pos]
    b, g, r = int(b), int(g), int(r)
    print(f"RGB Value: ({r}, {g}, {b})")  # Print the RGB value

    # Get the color name based on the RGB values
    color_name = get_color_name(r, g, b)

    # Update the label with the detected color info
    color_label.config(text=f"Color: {color_name} (R={r}, G={g}, B={b})", bg=f"#{r:02x}{g:02x}{b:02x}")

# Create the GUI window
root = Tk()
root.title("Color Detection")

# Canvas for displaying the image
canvas = Canvas(root, bg="gray")
canvas.pack()

# Load the image automatically on startup
open_image()

# Bind mouse click to detect color
canvas.bind("<Button-1>", detect_color)

# Buttons for actions
button_frame = Label(root)
button_frame.pack()

exit_button = Button(button_frame, text="Exit", command=root.destroy)
exit_button.pack(side="left", padx=5, pady=5)

# Label for displaying detected color
color_label = Label(root, text="Color: ", font=("Helvetica", 14), width=50, bg="white")
color_label.pack()

root.mainloop()