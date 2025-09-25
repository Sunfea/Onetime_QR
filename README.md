# 🧾 Django QR Code Generator

A Django-based web app that generates QR codes from user input. Users enter their name, email, starting station, and destination — and receive a downloadable QR code with that info encoded.

## 🔧 Features

- Form-based input with validation
- QR code generation using `qrcode` library
- In-memory image streaming and saving
- Media file handling via Django's `FileSystemStorage`
- Success page with QR preview and journey details
- Database logging of submissions

## 🛠️ Tech Stack

- Django (Python)
- qrcode, io, ContentFile
- HTML templates
- MEDIA_ROOT for file storage

## 🚀 Usage

Run the server and visit `/generator/` to fill the form and generate your QR code.