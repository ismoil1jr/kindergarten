from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Program, Enrollment, Visit
from ipware import get_client_ip
import logging
import requests

logger = logging.getLogger(__name__)

# Telegram sozlamalari
TELEGRAM_BOT_TOKEN = '8056658178:AAHD5eUwFRVZVWAXp4s0yPDBwg4CvZ3Zauw'
TELEGRAM_ADMIN_CHAT_IDS = [5690099705]

def send_telegram_notification(enrollment):
    """Telegramga chiroyli formatdagi xabar yuborish"""
    try:
        program_name = enrollment.program.name if enrollment.program else "Tanlanmagan"
        
        message = (
            "🎉 *Yangi ro'yxatdan o'tish!* 🎉\n\n"
            f"👨 Otasing ismi: *{enrollment.father_name}*\n"
            f"👩 Onasing ismi: *{enrollment.mother_name}*\n"
            f"🧒 Bolaning ma'lumotlari: *{enrollment.child_gender}*, {enrollment.child_age} yosh\n"
            f"📅 Bolaning Tug'ilgan sanasi: *{enrollment.child_dob}*\n"
            f"📱 Telefon raqam: `{enrollment.phone}`\n"
            f"🏠 Manzil: _{enrollment.address}_\n"
            f"🌐 IP: `{enrollment.ip_address}`\n"
            f"⏰ Vaqt: {enrollment.created_at.strftime('%Y-%m-%d %H:%M')}"
        )

        for chat_id in TELEGRAM_ADMIN_CHAT_IDS:
            url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
            payload = {
                "chat_id": chat_id,
                "text": message,
                "parse_mode": "Markdown"
            }
            response = requests.post(url, json=payload)
            
            if response.status_code != 200:
                logger.error(f"Xatolik {chat_id} ga yuborishda: {response.json()}")

    except Exception as e:
        logger.error(f"Xabar yuborishda xatolik: {str(e)}")


def home(request):
    programs = Program.objects.all()
    
    # Saytga kirishlarni hisoblash
    ip, _ = get_client_ip(request)
    if ip:
        Visit.objects.create(ip_address=ip, user_agent=request.META.get('HTTP_USER_AGENT', 'Noma\'lum'))
    total_visits = Visit.objects.count()
    
    if request.method == 'POST':
        father_name = request.POST.get('father-name', '').strip()
        mother_name = request.POST.get('mother-name', '').strip()
        child_gender = request.POST.get('child-gender', '').strip()
        child_age = request.POST.get('child-age', '').strip()
        child_dob = request.POST.get('child-dob', '').strip()
        address = request.POST.get('address', '').strip()
        phone = request.POST.get('phone', '').strip()
        program_id = request.POST.get('program', '').strip()
        
        if not all([father_name, mother_name, child_gender, child_age, child_dob, address, phone]):
            messages.error(request, "Iltimos, barcha majburiy maydonlarni to'ldiring!")
            return render(request, 'index.html', {
                'programs': programs,
                'form_data': request.POST
            })
        
        try:
            program = Program.objects.get(id=program_id) if program_id else None
        except Program.DoesNotExist:
            program = None
        
        ip, _ = get_client_ip(request)
        if ip is None:
            ip = request.META.get('REMOTE_ADDR', 'Noma\'lum')
        
        user_agent = request.META.get('HTTP_USER_AGENT', 'Noma\'lum')
        
        enrollment = Enrollment.objects.create(
            father_name=father_name,
            mother_name=mother_name,
            child_gender=child_gender,
            child_age=child_age,
            child_dob=child_dob,
            address=address,
            phone=phone,
            program=program,
            ip_address=ip,
            user_agent=user_agent
        )
        
        send_telegram_notification(enrollment)
        messages.success(request, "Ro'yxatdan o'tish muvaffaqiyatli yakunlandi!")
        return redirect('home')
    
    return render(request, 'index.html', {'programs': programs, 'total_visits': total_visits})








