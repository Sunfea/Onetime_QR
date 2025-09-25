from django.shortcuts import render
from scanner.forms import genForm
import qrcode
import io
from django.conf import settings
from django.core.files.storage import FileSystemStorage
from django.core.files.base import ContentFile
from scanner.models import genQrModel
import os
from django.shortcuts import render
from django.core.files.storage import FileSystemStorage
from PIL import Image
from pyzbar.pyzbar import decode


# Create your views here.

def genView(request):
    if request.method == 'POST':
        form = genForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data['name']
            email = form.cleaned_data['email'] 
            start = form.cleaned_data['start']
            destination = form.cleaned_data['destination']
            
            qr_content = f"{name}|{email}|{start}|{destination}"
            qr_code = qrcode.make(qr_content)
            stream_io = io.BytesIO()
            qr_code.save(stream=stream_io, format='PNG')
            stream_io.seek(0)
            qr_storage_path = os.path.join(settings.MEDIA_ROOT, 'qr_codes')
            fs = FileSystemStorage(location = qr_storage_path, base_url='/media/qr_codes')
            filename = f"{start}_{destination}-{name}.png"
            qr_data = stream_io.read()
            if not qr_data:
                raise ValueError("QR stream is empty")
            qr_image_content = ContentFile(qr_data, name=filename)
            if not qr_data:
                raise ValueError("QR stream is empty")
            fs.save(filename, qr_image_content)
            qr_url = fs.url(filename)
            
            try:
                genQrModel.objects.create(name=name, email=email, start=start, destination=destination)
            except Exception as e:
                print("Error saving to DB:", e)
            return render(request, 'success.html', {'name': name, 'qr_url': qr_url, 'start':start, 'destination':destination})
        
        else:
            return render(request, 'generator.html', {'form': form})
    else:
        form = genForm()
    return render(request, 'generator.html', {'form': form})


from django.shortcuts import render
from django.core.files.storage import FileSystemStorage
from PIL import Image
from pyzbar.pyzbar import decode
from scanner.models import genQrModel
import os

def scannerView(request):
    if request.method == 'POST' and request.FILES.get('qr_image'):
        qr_image = request.FILES['qr_image']
        fs = FileSystemStorage(location='media/scanned_qr', base_url='/media/scanned_qr/')
        filename = fs.save(qr_image.name, qr_image)
        file_path = fs.path(filename)
        # print(file_path)

        try:
            img = Image.open(file_path)
            decoded_data = decode(img)

            if decoded_data:
                qr_text = decoded_data[0].data.decode('utf-8')

                # ✅ Delete the uploaded image file immediately
                if os.path.exists(file_path):
                    os.remove(file_path)

                # ✅ Extract data from QR
                parts = qr_text.split('|')
                if len(parts) >= 4:
                    name = parts[0].strip()
                    email = parts[1].strip()
                    start = parts[2].strip()
                    destination = parts[3].strip()

                    # ✅ Try to find and delete matching DB entry
                    match = genQrModel.objects.filter(
                        name=name,
                        email=email,
                        start=start,
                        destination=destination
                    ).first()

                    if match:
                        match.delete()  # ✅ Delete the entry permanently

                        # ✅ Delete the QR image from qr_codes folder
                        qr_filename = f"{start}_{destination}.png"
                        qr_path = os.path.join(settings.MEDIA_ROOT, 'qr_codes', qr_filename)
                        if os.path.exists(qr_path):
                            os.remove(qr_path)

                        return render(request, 'scanner.html', {
                            'success': f"QR scanned successfully! Journey: {start} ➡️ {destination}"
                        })
                    else:
                        error = "Incorrect QR: No matching entry found. It may have already been used."
                else:
                    error = "QR content is incomplete or malformed."
            else:
                error = "QR code could not be decoded."
        except Exception as e:
            error = f"Error decoding image: {str(e)}"

        return render(request, 'scanner.html', {'error': error})

    return render(request, 'scanner.html')

