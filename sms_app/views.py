import os
import requests
from django.shortcuts import render
from django.contrib import messages
from .forms import SMSForm

def send_sms_view(request):
    form = SMSForm()
    if request.method == 'POST':
        form = SMSForm(request.POST)
        if form.is_valid():
            phone = form.cleaned_data['phone_number']
            text = form.cleaned_data['message']

            # Kunin ang API Key mula sa .env
            api_key = os.environ.get('TEXTBEE_API_KEY')

            if not api_key:
                messages.error(request, "Server configuration error: TextBee API Key is missing.")
                return render(request, 'sms_app/send_sms.html', {'form': form})

            try:
                # TextBee API endpoint
                url = "https://api.textbee.dev/api/v1/gateway/send-sms"
                headers = {
                    "x-api-key": api_key,
                    "Content-Type": "application/json"
                }
                
                # Format ng phone para sa TextBee (tinatanggal ang +)
                clean_phone = phone.replace("+", "")

                payload = {
                    "recipients": [clean_phone],
                    "message": text
                }

                response = requests.post(url, json=payload, headers=headers)
                result = response.json()

                if response.status_code == 200 or response.status_code == 201:
                    messages.success(request, f"Message submitted to TextBee! Batch ID: {result.get('data', {}).get('smsBatchId', 'N/A')}")
                else:
                    messages.error(request, f"TextBee error: {result.get('message', 'Unknown error')}")

            except Exception as e:
                import traceback
                messages.error(request, f"An error occurred: {str(e)} | Traceback: {traceback.format_exc()}")

    return render(request, 'sms_app/send_sms.html', {'form': form})