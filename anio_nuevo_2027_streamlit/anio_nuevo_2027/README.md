# Año Nuevo 2027 · LIVANI

## 1. Base de datos (Supabase, plan gratuito)
1. Crea un proyecto en supabase.com.
2. SQL Editor: pega y ejecuta `supabase.sql`.
3. Authentication > Sign In / Providers: desactiva "Allow new users to sign up".
4. Authentication > Users > Add user: tu correo y contraseña (marca Auto Confirm).
5. Copia el UID de ese usuario y ejecuta en SQL Editor:
   `insert into public.admins values ('TU-UID');`
6. Copia la URL del proyecto y la clave anon/publishable en `config.js`.

## 2. Publicar en GitHub Pages
1. Descomprime el ZIP y sube su CONTENIDO (incluidas las carpetas) en
   https://github.com/Livani12/fasdsa/upload
2. Settings > Pages > Deploy from a branch > main > / (root).
3. Página: https://livani12.github.io/fasdsa/
4. Panel privado: https://livani12.github.io/fasdsa/admin/

## 3. Prueba
Envía un deseo desde el celular y confirma que aparece en /admin desde otro equipo.

Nota: el plan gratuito de Supabase puede pausar proyectos sin actividad; revísalo antes de compartir el enlace.
