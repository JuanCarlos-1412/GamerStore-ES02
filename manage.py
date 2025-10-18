# 1) Dile a Git quién eres (usa el mismo correo de tu GitHub)
git config --global user.name "Tu Nombre"
git config --global user.email "tu-correo@ejemplo.com"

# 2) Crea el commit inicial
git add -A
git commit -m "Init: GamerStore ES02"

# 3) Asegura que la rama principal sea main y empuja
git branch -M main
git push -u origin main
