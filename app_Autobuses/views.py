from django.shortcuts import render, redirect, get_object_or_404
from .models import Ruta

def inicio_autobuses(request):
    return render(request, 'inicio.html')

def agregar_ruta(request):
    if request.method == 'POST':
        clave_ruta = request.POST['clave_ruta']
        nombre_ruta = request.POST['nombre_ruta']
        terminal_origen = request.POST['terminal_origen']
        terminal_destino = request.POST['terminal_destino']
        distancia_km = request.POST['distancia_km']
        duracion_estimada_min = request.POST['duracion_estimada_min']
        precio_base = request.POST['precio_base']
        disponible = 'disponible' in request.POST
        
        Ruta.objects.create(
            clave_ruta=clave_ruta,
            nombre_ruta=nombre_ruta,
            terminal_origen=terminal_origen,
            terminal_destino=terminal_destino,
            distancia_km=distancia_km,
            duracion_estimada_min=duracion_estimada_min,
            precio_base=precio_base,
            disponible=disponible
        )
        return redirect('ver_rutas')
    
    return render(request, 'ruta/agregar_ruta.html')

def ver_rutas(request):
    rutas = Ruta.objects.all()
    return render(request, 'ruta/ver_rutas.html', {'rutas': rutas})

def actualizar_ruta(request, ruta_id):
    ruta = get_object_or_404(Ruta, id=ruta_id)
    
    if request.method == 'POST':
        ruta.clave_ruta = request.POST['clave_ruta']
        ruta.nombre_ruta = request.POST['nombre_ruta']
        ruta.terminal_origen = request.POST['terminal_origen']
        ruta.terminal_destino = request.POST['terminal_destino']
        ruta.distancia_km = request.POST['distancia_km']
        ruta.duracion_estimada_min = request.POST['duracion_estimada_min']
        ruta.precio_base = request.POST['precio_base']
        ruta.disponible = 'disponible' in request.POST
        ruta.save()
        return redirect('ver_rutas')
    
    return render(request, 'ruta/actualizar_ruta.html', {'ruta': ruta})

def borrar_ruta(request, ruta_id):
    ruta = get_object_or_404(Ruta, id=ruta_id)
    
    if request.method == 'POST':
        ruta.delete()
        return redirect('ver_rutas')
    
    return render(request, 'ruta/borrar_ruta.html', {'ruta': ruta})