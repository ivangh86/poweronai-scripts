# Activar el pago por uso, con freno

**Quién:** administrador de Power Platform (crear el plan también puede hacerlo el administrador del entorno), con permiso de propietario o colaborador en la suscripción de Azure.

## Conectar

- [ ] Azure: crear un grupo de recursos en la suscripción que va a pagar.
- [ ] Centro de administración de Power Platform > Licencias > Copilot Studio > Nuevo plan de facturación.
- [ ] Nombre solo con letras, suscripción y grupo.
- [ ] Medidor: Copilot Studio. Desmarcar «Windows 365 para agentes» si no se usa.
- [ ] Entorno: el de los agentes. Guardar y esperar a «Habilitado».

## Frenar

| Freno | Dónde | Qué hace |
|---|---|---|
| Presupuesto | Azure > Administración de costos > Presupuestos | Avisa. No para |
| Aviso al 80 % | Power Platform > Licencias > Copilot Studio > Administrar agentes > el agente | Avisa. Viene puesto |
| Desactivar al 100 % | El mismo panel | Para el agente. **Viene sin marcar** |

- El agente no sale en la lista hasta que consume sus primeros créditos: ponle el límite el primer día.
- No para al instante ni frena los flujos que lanza el agente. Deja margen.
- Va agente por agente.

## Desconectar

El plan > Editar > Agregar o quitar entornos > desmarcar el entorno > Actualizar entornos > Guardar. Lo ya consumido se paga.
