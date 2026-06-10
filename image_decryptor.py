from PIL import Image

key = 50

# Open encrypted image
image = Image.open("encrypted_dog.png")

# Create copy for decryption
decrypted_image = image.copy()
pixels = decrypted_image.load()

# Decrypt the image
for i in range(decrypted_image.size[0]):
    for j in range(decrypted_image.size[1]):
        r, g, b = pixels[i, j]

        pixels[i, j] = (
            (r - key) % 256,
            (g - key) % 256,
            (b - key) % 256
        )

# Save decrypted image
decrypted_image.save("decrypted_dog.png")

print("Image decrypted successfully!")