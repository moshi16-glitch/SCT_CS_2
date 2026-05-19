from PIL import Image
Img = Image.open("cat.jpeg") 
pixels = Img.load()
width,height = Img.size
for x in range(width):
    for y in range(height):
        r, g, b = pixels[x, y]
        new_r = (r*4) % 256
        new_g = (g-64) % 256
        new_b = (b*40) % 256
        pixels[x, y] = (new_r, new_g, new_b)

Img.save("encrypted_cat.png")
print("Photo Encryption Successful!")

