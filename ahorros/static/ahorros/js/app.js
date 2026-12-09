
document.addEventListener('DOMContentLoaded', function () {
    const metaForm = document.getElementById('metaForm');
    const movimientoForm = document.getElementById('movimientoForm');

    if (metaForm) {
        metaForm.addEventListener('submit', function (event) {
            const nombre = metaForm.querySelector('[name="nombre"]').value.trim();
            const cantidad = parseFloat(metaForm.querySelector('[name="cantidad_objetivo"]').value);

            if (!nombre || isNaN(cantidad) || cantidad <= 0) {
                event.preventDefault();
                alert('Ingresa un nombre y una cantidad válida para tu meta.');
            }
        });
    }

    if (movimientoForm) {
        movimientoForm.addEventListener('submit', function (event) {
            const meta = movimientoForm.querySelector('[name="meta"]').value;
            const cantidad = parseFloat(movimientoForm.querySelector('[name="cantidad"]').value);

            if (!meta || isNaN(cantidad) || cantidad <= 0) {
                event.preventDefault();
                alert('Selecciona una meta e ingresa una cantidad válida.');
            }
        });
    }
});
