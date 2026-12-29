# Contexto del proyecto: lab-bonos-tokenizados

## Qué es
Laboratorio de aprendizaje y pieza de portfolio. Modela un bono tokenizado de prueba con ISIN y DTI, liquidación entrega contra pago (DvP) en un ledger simulado y mensajes ISO 20022 sese validados contra los XSD oficiales. No es un producto: sin dinero real, sin mainnet.

## Reglas fijas
- Todo identificador (ISIN, DTI, LEI) es ficticio y lo dice con el prefijo TEST o una nota.
- El XSD oficial de iso20022.org es el árbitro: si un elemento no está en el XSD, no existe.
- Nada toca el ledger sin un mensaje que pasó la validación del esquema.
- El ledger vive detrás de una interfaz chica (emitir, transferir, saldo, bloquear), para poder cambiarlo por una testnet sin tocar la mensajería.

## Identificadores
- ISIN: identifica el instrumento (el bono).
- DTI (ISO 24165): identifica el token en un ledger concreto. Los tokens fungibles se agrupan en un EDTG con su propio DTI (guía ANNA-DTIF v1.4, junio de 2026).
- LEI: identifica al emisor.

## Mensajes ISO 20022
- Paquete: Settlement and Reconciliation, catálogo de iso20022.org, actualizado el 17/03/2026.
- sese.023 instrucción · sese.024 estado · sese.025 confirmación · sese.020 pedido de cancelación · sese.027 estado de la cancelación (confirmar estos dos contra el XSD).
- Versiones usadas:
sese.020.001.09.xsd   pedido de cancelación      
sese.023.001.13.xsd   instrucción
sese.024.001.14.xsd   estado
sese.025.001.13.xsd   confirmación
sese.027.001.09.xsd   respuesta a la cancelación

## Stack
Python 3 · SQLite solo agregar, con hash encadenado · lxml o xmlschema · pytest con casos de rechazo · línea de comandos.

## Requisitos operativos
- Idempotencia: cada instrucción lleva clave única; un duplicado recibe la misma respuesta sin tocar el ledger.
- Reintentos: patrón outbox; si el proceso se corta a la mitad, no quedan estados a medias.
- Cancelaciones: se aceptan antes de liquidar y se rechazan después.
- Lotes: estado por ítem y reanudación sin pagar dos veces.

## Diario de decisiones
| Fecha | Decisión | Por qué |
| --- | --- | --- |
| 2026-12-21 | Ledger simulado en Python antes que testnet | Ver cada paso; la testnet queda opcional |

## Errores de agentes
Anotar acá cada vez que un agente invente un campo o una regla del estándar.
