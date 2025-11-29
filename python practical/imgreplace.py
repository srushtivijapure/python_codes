def image_replace(old_image_path,new_image_path):
    with open(new_image_path,"rb")as new_image:
        new_image_data=new_image.read()
    with open(old_image_path,"wb")as old_image:
        old_image.write(new_image_data)
        print("image replace")
old_image="infosys 1.png"
new_image="siddhi.png"
image_replace(old_image,new_image)
