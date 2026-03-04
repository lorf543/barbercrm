# BarberCRM 💈

MVP de CRM para barberías construido con Django + HTMX + Alpine.js + DaisyUI.

## Stack
- **Backend:** Django 5, Django AllAuth, Django Filter, Django HTMX
- **Frontend:** HTMX, Alpine.js, DaisyUI (tema claro/oscuro)
- **DB:** SQLite (cambiar a PostgreSQL en producción)

## Flujo del negocio
```
Barbería → Sucursal → Barbero → Cliente → Cita
```

## Instalación rápida

```bash
# 1. Clonar / descomprimir
cd barbercrm

# 2. Entorno virtual
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 3. Dependencias
pip install -r requirements.txt

# 4. Variables de entorno
cp .env.example .env

# 5. Base de datos
python manage.py migrate

# 6. Superusuario
python manage.py createsuperuser

# 7. Correr
python manage.py runserver
```

## Setup inicial (desde el admin)
1. Ve a `/admin/` y crea un **User** con role `owner`
2. Crea una **Barbershop** asignándola al owner
3. Crea una **Branch** (sucursal)
4. Crea un **Barber** vinculado a un usuario con role `barber`
5. Crea **Services**
6. ¡Listo! Accede al dashboard en `/dashboard/`

## Chat widget
Para integrar el chat en cualquier página pública:
```html
<!-- Agrega en tu HTML, reemplaza {BARBERSHOP_ID} -->
<div hx-get="/chat/{BARBERSHOP_ID}/" hx-trigger="load" hx-swap="innerHTML"></div>
<script src="https://unpkg.com/htmx.org@1.9.12"></script>
```

## Próximos pasos (roadmap)
- [ ] Conectar WhatsApp Business API para reemplazar el chat
- [ ] Webhook de Voiceflow para booking externo
- [ ] Calendario visual con FullCalendar
- [ ] Notificaciones push para barberos
- [ ] Reportes de ingresos
- [ ] Integración de pagos (Stripe / local)
