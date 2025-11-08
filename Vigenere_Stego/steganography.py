# steganography.py
from PIL import Image

def text_to_binary(text):
    return ''.join(format(ord(i), '08b') for i in text)

def binary_to_text(binary):
    chars = [binary[i:i+8] for i in range(0, len(binary), 8)]
    return ''.join(chr(int(b, 2)) for b in chars)

def hide_text_in_image(image_path, output_path, secret_text):
    img = Image.open(image_path)
    binary_secret = text_to_binary(secret_text + "#####")  # delimiter akhir pesan
    data_index = 0
    img_data = list(img.getdata())

    new_data = []
    for pixel in img_data:
        if data_index < len(binary_secret):
            new_pixel = list(pixel)
            for i in range(3):
                if data_index < len(binary_secret):
                    new_pixel[i] = (new_pixel[i] & ~1) | int(binary_secret[data_index])
                    data_index += 1
            new_data.append(tuple(new_pixel))
        else:
            new_data.append(pixel)

    img.putdata(new_data)
    img.save(output_path)
    return output_path

def extract_text_from_image(stego_path):
    img = Image.open(stego_path)
    img_data = list(img.getdata())

    binary_data = ""
    for pixel in img_data:
        for i in range(3):
            binary_data += str(pixel[i] & 1)

    decoded_text = binary_to_text(binary_data)
    secret_text = decoded_text.split("#####")[0]
    return secret_text
