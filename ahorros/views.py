
from django.shortcuts import render, redirect, get_object_or_404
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
    if request.method == 'POST':
        MetaAhorro.objects.create(
            nombre=request.POST.get('nombre'),
            descripcion=request.POST.get('descripcion'),
            cantidad_objetivo=request.POST.get('cantidad_objetivo')
        )

        return redirect('metas')

    return render(request, 'ahorros/meta_form.html')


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

    if request.method == 'POST':
        meta_id = request.POST.get('meta')
        cantidad = request.POST.get('cantidad')

        try:
            cantidad = Decimal(cantidad)

            if cantidad <= 0:
                raise InvalidOperation

            meta = get_object_or_404(
                MetaAhorro,
                id=meta_id,
                completada=False
            )

            meta.registrar_deposito(cantidad)

            return redirect('movimientos')

        except (InvalidOperation, TypeError, ValueError):
            return render(
                request,
                'ahorros/movimiento_form.html',
                {
                    'metas': metas,
                    'error': 'Ingresa una cantidad válida.'
                }
            )

    return render(
        request,
        'ahorros/movimiento_form.html',
        {'metas': metas}
    )
