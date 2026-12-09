
from django.shortcuts import render, redirect
from django.db.models import Sum
from decimal import Decimal, InvalidOperation
from .models import MetaAhorro, Movimiento


def dashboard(request):
    metas = MetaAhorro.objects.all()

    total_ahorrado = Movimiento.objects.aggregate(
        total=Sum('cantidad')
    )['total'] or Decimal('0.00')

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
    return render(request, 'ahorros/metas.html', {'metas': metas})


def crear_meta(request):
    error = None

    if request.method == 'POST':
        nombre = request.POST.get('nombre', '').strip()
        descripcion = request.POST.get('descripcion', '').strip()

        try:
            cantidad = Decimal(request.POST.get('cantidad_objetivo', ''))

            if not nombre:
                error = 'El nombre de la meta es obligatorio.'
            elif cantidad <= 0:
                error = 'La cantidad objetivo debe ser mayor a cero.'
            else:
                MetaAhorro.objects.create(
                    nombre=nombre,
                    descripcion=descripcion,
                    cantidad_objetivo=cantidad
                )
                return redirect('metas')

        except (InvalidOperation, TypeError, ValueError):
            error = 'Ingresa una cantidad válida.'

    return render(
        request,
        'ahorros/meta_form.html',
        {'error': error}
    )


def movimientos(request):
    movimientos = Movimiento.objects.select_related(
        'meta'
    ).all().order_by('-fecha')

    return render(
        request,
        'ahorros/movimientos.html',
        {'movimientos': movimientos}
    )


def crear_movimiento(request):
    metas = MetaAhorro.objects.filter(completada=False)
    error = None

    if request.method == 'POST':
        meta_id = request.POST.get('meta')
        cantidad = request.POST.get('cantidad')

        try:
            cantidad = Decimal(cantidad)

            if cantidad <= 0:
                error = 'El depósito debe ser mayor a cero.'
            else:
                meta = MetaAhorro.objects.filter(
                    id=meta_id,
                    completada=False
                ).first()

                if meta is None:
                    error = 'Selecciona una meta válida.'
                else:
                    meta.registrar_deposito(cantidad)
                    return redirect('movimientos')

        except (InvalidOperation, TypeError, ValueError):
            error = 'Ingresa una cantidad válida.'

    return render(
        request,
        'ahorros/movimiento_form.html',
        {
            'metas': metas,
            'error': error
        }
    )
