# Cuánto dinero queda inmovilizado

## Armá un calendario por fecha real

En [movimientos.csv](../plantillas/movimientos.csv) registrá seña, saldo, control, flete, gastos de despacho, retiro, publicidad, cobros netos, devoluciones y utilización efectiva de créditos. Calculá en cada fecha el saldo acumulado a partir del dinero que decidiste asignar. La mayor falta de fondos determina el refuerzo mínimo antes del colchón de contingencia.

**Ejemplo en USD equivalentes**, sin caja inicial ni costos fijos. Es el [lote de 100](../casos/lote.md). Los días son ficticios.

| Día | Movimiento | Flujo | Acumulado |
|---|---|---:|---:|
| 0 | Seña | −90 | −90 |
| 15 | Saldo y control | −240 | −330 |
| 20 | Origen, flete, seguro | −170 | −500 |
| 30 | Destino y tributos | −230 | −730 |
| 50 | Cobro de 40 ventas después de sus variables | +328 | −402 |
| 80 | Cobro de otras 55 | +451 | +49 |
| 100 | Ahorro de caja por un crédito efectivamente aplicado | +80 | +129 |

El piso es −730. Si adelantás publicidad o reponés antes de cobrar, la necesidad puede superar USD 730. El último renglón supone que hay un impuesto contra el cual computar el crédito. No representa una devolución bancaria automática. Confirmá ese hecho antes de darlo por disponible.

## Tres pruebas

1. **Demora.** Sumá días reales de guarda, tarifa por día, vencimientos, financiación y pérdida de temporada. Cambiá la fecha de los cobros.
2. **Rotación.** Si sólo vendés 40, quedan 55 aptas en inventario. No tienen el mismo riesgo que unidades dañadas. Estimá su valor de liquidación, tiempo de salida y costo de mantenerlas.
3. **Reposición.** Si el costo de recomprar sube y el precio local sigue fijo, calculá de nuevo el margen con el próximo lote. Separá resultado histórico y capacidad de reponer.

**Punto de pedido orientativo.** Ventas diarias sostenibles × días desde la orden hasta disponer del producto + reserva. A dos unidades diarias, 30 días de ciclo y diez unidades de reserva, el punto es 70 unidades. Contrastalo con el stock utilizable más órdenes confirmadas menos compromisos y con tu caja. Sin datos propios, trabajá con un rango.

---

[Inicio](../README.md) · [Índice](../INDEX.md) · [Fuentes y vigencia](../fuentes/README.md) · Revisión 16/12/2026
