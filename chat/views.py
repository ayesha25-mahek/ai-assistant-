# from django.http import JsonResponse
# from django.views.decorators.csrf import csrf_exempt
# from django.views.decorators.http import require_http_methods
# import json
# from .services import chat_with_ai

# @csrf_exempt
# @require_http_methods(["POST"])
# def chat(request):
#     data = json.loads(request.body)
#     message = data['message']
#     response = chat_with_ai(message)
#     return JsonResponse({'reply': response})
# from django.http import HttpResponse

# def home(request):
#     return HttpResponse("Hello, your AI assistant is working 🚀")
from django.http import JsonResponse, HttpResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from django.shortcuts import render
import json
from .services import chat_with_ai

# -----------------------
# 1️⃣ Render Chat Page
# -----------------------
def home(request):
    """
    Render the chat page for web users.
    """
    return render(request, "chat/index.html")  # make sure chat/index.html exists


# -----------------------
# 2️⃣ API Endpoint for Web Chat
# -----------------------
@csrf_exempt
@require_http_methods(["POST"])
def chat_api(request):
    """
    API endpoint for sending chat messages from web frontend.
    Expects JSON: {"message": "..."}
    Returns JSON: {"reply": "..."}
    """
    try:
        data = json.loads(request.body)
        message = data.get('message', '')
        response = chat_with_ai(message)
        return JsonResponse({'reply': response})
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=400)


# -----------------------
# 3️⃣ Twilio WhatsApp Webhook
# -----------------------
@csrf_exempt
@require_http_methods(["POST"])
def whatsapp_webhook(request):
    """
    Endpoint for Twilio WhatsApp messages.
    Twilio sends POST requests with 'Body' parameter.
    Responds with TwiML XML.
    """
    incoming_msg = request.POST.get('Body', '')
    reply = chat_with_ai(incoming_msg)

    # Twilio XML response
    twilio_response = f"""<?xml version="1.0" encoding="UTF-8"?>
<Response>
    <Message>{reply}</Message>
</Response>"""
    return HttpResponse(twilio_response, content_type='text/xml')