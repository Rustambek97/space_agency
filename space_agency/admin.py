from django.contrib import admin
from django.utils.html import format_html
from .models import Planet, Booking

@admin.register(Planet)
class PlanetAdmin(admin.ModelAdmin):
    # Jadval ustunlari sifatida nimalar ko'rinishi
    list_display = ('id', 'show_image', 'name', 'distance_from_earth', 'price_per_ticket', 'capacity',
                    'available_seats')

    # Qaysi ustunlar bosilganda tahrirlash sahifasiga o'tishi
    list_display_links = ('id', 'name')

    # Qidiruv tizimi (Nomi va ta'rifi bo'yicha qidirish)
    search_fields = ('name', 'description')

    # Narxi bo'yicha tartiblash imkoniyati
    list_filter = ('price_per_ticket',)

    # Admin panelning o'zida rasmni kichkina qilib ko'rsatish funksiyasi
    def show_image(self, obj):
        if obj.image:
            # {} belgilari ichiga qiymatni format_html o'zi xavfsiz joylashtiradi
            return format_html('<img src="{}" width="50" height="50" style="object-fit: cover; border-radius: 4px;" />',
                               obj.image.url)
        return "Rasm yo'q"

    show_image.short_description = 'Rasm'  # Ustun nomi

    # Qiziqarli qo'shimcha: Qolgan bo'sh joylarni hisoblab ko'rsatuvchi ustun
    def available_seats(self, obj):
        total_booked = sum(b.tickets_count for b in obj.bookings.all())
        return obj.capacity - total_booked

    available_seats.short_description = 'Bo\'sh joylar'


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    # Jadval ustunlari
    list_display = ('id', 'user', 'planet', 'tickets_count', 'booked_at')

    # O'ng tomonda turadigan qulay filtrlar (Sayyora va vaqt bo'yicha)
    list_filter = ('planet', 'booked_at')

    # Foydalanuvchi nomi bo'yicha qidirish (user modeli ForeignKey bo'lgani uchun user__username deb yoziladi)
    search_fields = ('user__username', 'planet__name')

    # Faqat o'qish uchun mo'ljallangan maydon (Buyurtma vaqtini o'zgartirib bo'lmaydi)
    readonly_fields = ('booked_at',)