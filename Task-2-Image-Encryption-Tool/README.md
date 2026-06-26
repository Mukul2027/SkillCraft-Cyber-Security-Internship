# Task 2 - Image Encryption Tool

## 📌 Objective

Develop a Python application that encrypts and decrypts images using simple pixel manipulation techniques. This project demonstrates basic image processing concepts by modifying RGB pixel values.

---

## ✨ Features

- Encrypt images using pixel manipulation
- Decrypt encrypted images
- Supports multiple encryption methods:
  - Invert Colors
  - Add Pixel Shift
  - Swap RGB Channels
- Saves the processed image automatically
- Simple and user-friendly command-line interface

---

## 🛠️ Technologies Used

- Python
- Pillow (PIL)

---

## 📂 Project Files

- `image_encryption.py` – Main Python program
- `original.png` – Original input image
- `encrypted.png` – Encrypted output image
- `Screenshot.png` – Program execution screenshot

---

## ▶️ How to Run

1. Install the required library:

```bash
pip install pillow
```

2. Run the program:

```bash
python image_encryption.py
```

3. Select whether to encrypt or decrypt an image.

4. Enter:
- Input image path
- Output image name
- Encryption method (`invert`, `add`, or `swap`)

---

## 📸 Output

The program processes the input image and saves the encrypted or decrypted image based on the selected operation.

Example:

- Input Image: `original.png`
- Output Image: `encrypted.png`

A sample execution is available in `Screenshot.png`.

---

## 📚 Learning Outcomes

- Image processing using Python
- Pixel-level image manipulation
- Working with RGB color values
- File handling using Pillow
- Implementing basic image encryption techniques