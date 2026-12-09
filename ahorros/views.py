
from django.shortcuts import render, redirect
from django.db.models import Sum
from .models import MetaAhorro, Movimiento


def dashboard(request):
    metas = MetaAhorro.objects.all()
    total_ahorrado = Movimiento.objects.aggregate(total=Sum('cantidad'))['total'] or 0
    total_metas = metas.count()
    metas_completadas = metas.filter(completada=True).count()

    context = {
        'metas': metas,
        'total_ahorrado': total_ahorrado,
        'total_metas': total_metas,
        'metas_completadas': metas_completadas,
    }

    return render(request, 'ahorros/dashboard.html', context)

    metas = MetaAhorro.objects.all()
    total_ahorrado = Movimiento.objects.aggregate(total=Sum('cantidad'))['total'] or 0
    meta.faltante = max(meta.cantidad_objetivo - meta.total_ahorrado, 0)
    total_metas = metas.count()
    metas_completadas = metas.filter(completada=True).count()

    context = {
        'metas': metas,
        'total_ahorrado': total_ahorrado,
        'total_metas': total_metas,
        'metas_completadas': metas_completadas,
    }

    return render(request, 'ahorros/dashboard.html', context)


def metas(request):
    metas = MetaAhorro.objects.all()

    for meta in metas:
        meta.total_ahorrado = meta.movimientos.aggregate(
            total=Sum('cantidad')
        )['total'] or 0

        meta.faltante = max(
            meta.cantidad_objetivo - meta.total_ahorrado, 0
        )

        meta.porcentaje = min(
            (meta.total_ahorrado / meta.cantidad_objetivo) * 100,
            100
        )

    return render(request, 'ahorros/metas.html', {'metas': metas})
    metas = MetaAhorro.objects.all()

    for meta in metas:
        meta.total_ahorrado = meta.movimientos.aggregate(
            total=Sum('cantidad')
        )['total'] or 0

        meta.porcentaje = min(
            (meta.total_ahorrado / meta.cantidad_objetivo) * 100,
            100
        )

    return render(request, 'ahorros/metas.html', {'metas': metas})


def crear_meta(request):
    if request.method == 'POST':
        MetaAhorro.objects.create(
            nombre=request.POST.get('nombre'),
            descripcion=request.POST.get('descripcion'),
            cantidad_objetivo=request.POST.get('cantidad_objetivo')
        )
        return redirect('metas')

    return render(request, 'ahorros/meta_form.html')


def movimientos(request):
    movimientos = Movimiento.objects.select_related('meta').all().order_by('-fecha')
    return render(request, 'ahorros/movimientos.html', {'movimientos': movimientos})



def crear_movimiento(request):
    metas = MetaAhorro.objects.filter(completada=False)

    if request.method == 'POST':
        meta_id = request.POST.get('meta')
        cantidad = request.POST.get('cantidad')

        Movimiento.objects.create(
            meta_id=meta_id,
            cantidad=cantidad
        )

        meta = MetaAhorro.objects.get(id=meta_id)

        total_ahorrado = meta.movimientos.aggregate(
            total=Sum('cantidad')
        )['total'] or 0

        if total_ahorrado >= meta.cantidad_objetivo:
            meta.completada = True
            meta.save()

        return redirect('movimientos')

    return render(request, 'ahorros/movimiento_form.html', {'metas': metas})

    metas = MetaAhorro.objects.filter(completada=False)

    if request.method == 'POST':
        meta_id = request.POST.get('meta')
        cantidad = request.POST.get('cantidad')

    Movimiento.objects.create(
        meta_id=meta_id,
        cantidad=cantidad
    )

    meta = MetaAhorro.objects.get(id=meta_id)

    total_ahorrado = meta.movimientos.aggregate(
        total=Sum('cantidad')
    )['total'] or 0

    if total_ahorrado >= meta.cantidad_objetivo:
        meta.completada = True
        meta.save()

        return redirect('movimientos')

    return render(request, 'ahorros/movimiento_form.html', {'metas': metas})
