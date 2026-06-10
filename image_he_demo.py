import tenseal as ts
import numpy as np
from PIL import Image

img = Image.open("input.jpg").convert("L")

# Resize image for faster encryption 
img = img.resize((32, 32))

# Convert image to numpy array
img_array = np.array(img, dtype=np.float32)

print("Image loaded successfully")
print("Image shape:", img_array.shape)

#Create CKKS encryption context
context = ts.context(
    ts.SCHEME_TYPE.CKKS,
    poly_modulus_degree=8192,
    coeff_mod_bit_sizes=[60, 40, 40, 60]
)

context.global_scale = 2**40

print("Encryption context created")

#flatten image pixels and normalize
flat_pixels = img_array.flatten()
flat_pixels = flat_pixels / 255.0

# Encrypt pixels (Packing + SIMD used here)
enc_pixels = ts.ckks_vector(context, flat_pixels.tolist())

print("Image encrypted successfully")

# Perform operation on encrypted pixels
# Increase brightness
enc_processed = enc_pixels + 0.25

print("Encrypted computation done")

# Decrypt pixels
dec_pixels = enc_processed.decrypt()

# Convert to numpy array
dec_pixels = np.array(dec_pixels)

# Denormalize
dec_pixels = dec_pixels * 255.0

# Reshape back to image
output_image = dec_pixels.reshape(img_array.shape)

# Fix value range
output_image = np.clip(output_image, 0, 255)

# Convert to uint8 format
output_image = output_image.astype(np.uint8)

print("Image decrypted successfully")

# Save output image
output = Image.fromarray(output_image)
output.save("output.png")

print("Output image saved as output.png")