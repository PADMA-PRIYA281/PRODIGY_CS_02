from PIL import Image

key = 50

# Open the original image
image = Image.open("dog.jpeg")

# Create a copy for encryption
encrypted_image = image.copy()
pixels = encrypted_image.load()

# Encrypt the image
for i in range(encrypted_image.size[0]):
    for j in range(encrypted_image.size[1]):
        r, g, b = pixels[i, j]

        pixels[i, j] = (
            (r + key) % 256,
            (g + key) % 256,
            (b + key) % 256
        )

# Save encrypted image
encrypted_image.save("encrypted_dog.png")

print("Image encrypted successfully!")