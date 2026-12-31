# Changelog

[Bahasa Indonesia](CHANGELOG.id.md) · [English](CHANGELOG.md) · [Deutsch](CHANGELOG.de.md) · [Français](CHANGELOG.fr.md) · [Русский](CHANGELOG.ru.md) · [Español](CHANGELOG.es.md) · [Polski](CHANGELOG.pl.md) · [Italiano](CHANGELOG.it.md) · [Tiếng Việt](CHANGELOG.vi.md) · [ไทย](CHANGELOG.th.md) · [Filipino](CHANGELOG.fil.md) · [Português](CHANGELOG.pt.md) · [Čeština](CHANGELOG.cs.md)

## 1.0.9

- «Reportar un error» ahora incluye una captura de la pantalla del juego en el registro, para ver y corregir más fácil los problemas visuales. La imagen solo viaja con el registro y nunca se guarda en tu galería.
- Informes de cierres falsos corregidos: salir con normalidad, reiniciar o abrir y cerrar el lanzador ya no cuenta como cierre inesperado. El envío automático del registro ahora solo ocurre tras un cierre real.

## 1.0.8

- Nuevo Spawn aleatorio en el panel Sistema: los puntos de inicio se ocultan y las posiciones se mezclan al empezar la partida. Los aliados se mantienen cerca, y en multijugador controla el dueño de la sala mientras los invitados siguen automáticamente.
- Las posiciones iniciales en multijugador ahora se mantienen sincronizadas para todos, incluidos los jugadores que se unen a una sala manualmente. Puntos de spawn, colores de jugador y equipos coinciden en todos los dispositivos, con indicador de sincronización en el lobby.
- Búsqueda de salas reparada: las salas en Server SEA se encuentran de nuevo de forma fiable, y las solicitudes de amistad muestran una insignia roja en la burbuja de chat hasta que aceptes o rechaces.
- Reportar un error ahora puede enviar tu registro directamente al desarrollador con una nota corta. El envío automático tras un cierre es opcional y está desactivado por defecto, y compartir el archivo de registro sigue guardando un zip con el registro actual y el anterior en Download.

## 1.0.7

- Nuevo editor de Ajuste en Herramientas: alcance, daño, HP, velocidad y coste de 140 unidades y edificios, hasta 10x, con valores originales y resultantes, búsqueda, filtros de clan y perfiles con nombre. Solo un jugador.
- El multijugador siempre usa estadísticas por defecto. Entrar al multijugador con Ajuste activo reinicia una vez con una explicación clara; tu perfil vuelve a estar activo al cerrar y reabrir la app.
- Carga más rápida: cada variante de estadísticas tiene su propia caché, cambiar entre defecto, Balance y Ajuste ya no reconstruye todo.
- Lista de amigos corregida: el desplazamiento ya no salta hacia arriba y un amigo que cambió su foto de perfil ya no aparece dos veces.
- La selección de unidad con doble toque es más segura con población alta, y todas las pantallas siguen ahora la orientación del lanzador.

## 1.0.6

- «Ver IA contra IA» está completo. Cómo funciona: activa «Ver IA contra IA» en el panel Sistema antes de la escaramuza, elige una IA para la ranura 1 como en las demás y empieza la partida. La niebla se abre automáticamente y solo miras; la cámara, el mapa y Stats siguen funcionando. Los bonos de Insane y Very Hard quedan desactivados, para una partida justa.
- Nueva tarjeta Stats IA: toca el icono Stats para ver en vivo arroz, agua, unidades y edificios, más las 14 estadísticas de la partida de cada IA. Las IA derrotadas aparecen tachadas, la IA elegida destaca y el menú de pausa está dentro de la tarjeta. La partida sigue mientras está abierta.
- Las notificaciones ahora cubren a todas las IA, con el nombre de la IA y el color de la ranura. La línea estándar sin nombre queda oculta.
- Mapa de espectador cuadrado como el original: arrástralo, cambia su tamaño, ocúltalo y tócalo para mover la cámara. El HUD inferior queda oculto mientras miras; el medidor de FPS se queda.
- Cámara Mixed reparada: pellizca para zoom plano, desliza dos dedos hacia arriba para inclinar en 3D y hacia abajo para volver a normal. Los modos de cámara ahora son 3D, Normal y Mixed.
- Textos del panel y del lanzador ordenados en los 13 idiomas. Server SEA ahora muestra cuántos jugadores están conectados.

## 1.0.5

- Descarga desde Steam corregida: el manifiesto correcto de septiembre ahora se comprueba primero, y el mensaje de error dice honestamente cuando no se encontró una versión compatible en Steam en lugar de afirmar que una descarga falló.
- Corregida la congelación del lobby multijugador durante varios segundos al entrar en una sala; los puntos de inicio permanecen visibles mientras carga.
- Las etiquetas de menús y paneles ahora se ajustan en varias líneas en lugar de cortarse, incluidos los controles de trucos.
- Nuevo interruptor «Ver IA contra IA» en el panel Sistema: en Escaramuza, el espacio 1 puede entregarse a la IA y tú solo miras. Las bonificaciones de recursos Insane/Very Hard permanecen apagadas al mirar, para una partida justa.

## 1.0.4

- Download from Steam (Experimental): se añadieron manifiestos candidatos de septiembre–octubre para que los propietarios obtengan la versión compatible. Cada candidato se comprueba con el tamaño y hash exactos del ejecutable antes de la descarga completa.

## 1.0.3

- Starting Point Selection: toca los puntos en la vista previa del mapa para elegir puntos de aparición para ti, aliados, IA y espacios multijugador. Los colores siguen el color y equipo elegidos, y Aliados cercanos coloca a los aliados en el punto más cercano.
- Desplaza listas de mapas, menús y desplegables arrastrando el texto; la barra de desplazamiento y las flechas siguen funcionando.
- Interruptor Balance en Herramientas > Mod: toca la fila para ver todos los cambios de unidades y la píldora para activar/desactivar (requiere reinicio).
- Los colores del lobby muestran salas de amigos, unibles, casi llenas y llenas de un vistazo.
- Download from Steam (Experimental) ahora comprueba manifiestos antiguos en busca de la versión compatible antes de descargar, y los errores de Steam van en el registro de informes.
- Gestionar mods abre el menú de mods directamente, el carrusel tiene 15 capturas y el registro ahora es logs/battlerealms.log.

## 1.0.2

- Descarga desde Steam (Experimental): inicia sesión con tu propia cuenta de Steam (QR o contraseña + Steam Guard) para descargar tu propia copia, con progreso, cancelar/reanudar y verificación de versión. Tu contraseña nunca se guarda ni se envía a nuestro servidor; recordar la cuenta solo guarda un token cifrado en tu dispositivo.
- Chat global y de amigos: toca un mensaje para traducirlo al idioma del lanzador y ajusta el tamaño de fuente del chat (Pequeño / Normal / Grande).
- Perfil: elige tu Clan y se sincroniza con tu avatar y la lista en línea; cambiar de Clan ya no reemplaza una foto de perfil personalizada.
- Las burbujas de respuesta ahora caben en el cajón de chat y la ventana libre sin cortarse.
- Server SEA está activado por defecto en una instalación nueva; si lo desactivaste antes, sigue desactivado.
- El diálogo de actualización ahora muestra las novedades en tu idioma, con enlace al registro de cambios completo.

## 1.0.1

- Selector de carpeta corregido en Android 10: las carpetas de almacenamiento vuelven a verse y las partidas/logs pueden escribirse en la carpeta del juego.

## 1.0.0

- Primera versión pública para Android 7 y posterior. Trae tu propia carpeta de Battle Realms: Zen Edition; no se incluyen archivos del juego. Selector manual de carpeta, además de detección en almacenamiento interno y Download.
- Campaña, escaramuza y multijugador, incluidas las dificultades de IA Very Hard e Insane.
- Juego en línea en Server SEA, con modos LAN y Server SEA + LAN, invitaciones de amigos a tu sala y estado de ocupación de salas.
- Chat global y mensajes privados con amigos: texto, imágenes, notas de voz, emoji, respuestas, menciones, reacciones, reportar y bloquear.
- Perfiles de jugador: apodo, avatar de clan o foto personalizada, biografía, estado de presencia, lista en línea y estado de partida en vivo con tiempo transcurrido.
- Controles táctiles y atajos personalizables, cursor trackpad con desplazamiento justo en el borde de la pantalla, correr con un toque y botones HP/UI.
- Lanzador y panel en el juego: ajustes gráficos, escala de renderizado, paleta de colores, medidor y gráfico de FPS, ping e indicador de batería.
- Elección de renderizador (ANGLE sobre Vulkan, Mesa Zink, GLES del sistema Android) y descargas opcionales de controladores GPU según tu dispositivo.
- 13 idiomas, intro de fuente oficial y entrada directa al juego.
- Gestor de mods para importar mods y mapas, pausa sin conexión desde el panel/chat y logs para reportes de errores.
- Trucos opcionales para un jugador tras un acuerdo por sesión; bloqueados en multijugador.
