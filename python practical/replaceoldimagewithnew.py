old_image_path = 'C:\Users\hp\Pictures\2.png'
new_image_path =C:\Users\hp\Pictures\siddhi.png"

with open(new_image_path, 'rb') as new_image, open(old_image_path, 'wb') as old_image:
    old_image.write(new_image.read())

print("Image replaced successfully!")
