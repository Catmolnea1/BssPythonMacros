
import os
print(os.getcwd())


"""
def find_images_on_screen(image_paths):
    while True:
        found_images = []
        for image_path in image_paths:
            try:
                position = pg.locateOnScreen(image_path)
                if position is not None:
                    found_images.append(image_path)
            except pg.ImageNotFoundException:
                pass
        if len(found_images) == 10:
            break
    return found_images


# Example usage
image_paths = [
    's1.png',
    's2.png'
]
while True:

    found_images = find_images_on_screen(image_paths)
    a = len(found_images)
    print(a)
"""


"""
# List of paths to the images you want to search for
image_paths = ['s1.png', 's2.png']

# Number of images found
num_images = 0

# Value of the hus variable
hus = 1.0

while True:
    # Take a screenshot of the screen
    screenshot = pyautogui.screenshot()

    # Convert the screenshot to OpenCV format
    screenshot_cv = np.array(screenshot)
    screenshot_cv = cv2.cvtColor(screenshot_cv, cv2.COLOR_RGB2BGR)

    # Search for each image in the screenshot
    for i, image_path in enumerate(image_paths):
        # Load the image to search for
        image = cv2.imread(image_path)

        # Perform template matching
        result = cv2.matchTemplate(screenshot_cv, image, cv2.TM_CCOEFF_NORMED)

        # Set a threshold for the template matching result
        threshold = 0.8
        locations = np.where(result >= threshold)

        if locations[0].size > 0:
            num_images += 1
            hus = 1.0 + (num_images * 0.1)
            break  # Stop searching after finding the first image

    # Adjust the sleep duration according to your needs
    # This determines how frequently the program takes screenshots
    pyautogui.sleep(1)
"""