# Producción sin filmación

## Recepción y elección de técnica

Inspeccioná la foto. Comprobá resolución, orientación, reflejos, esquinas, firma, perfil de color, marco, permiso de uso y datos del producto. Si la foto muestra una habitación, no trates el archivo entero como una reproducción frontal del cuadro. Para un detalle, usá solamente píxeles disponibles. Conservá el original intacto y separá obra, marco, fondo, textos y sonido.

| Necesidad | Camino recomendado | Control específico |
| --- | --- | --- |
| Una foto y una prueba inmediata | Maqueta local con FFmpeg | Encuadre, apertura y lectura |
| Detalles, dípticos y colecciones | Composición por capas y cortes en editor o secuencia con HyperFrames o Remotion si están operativos | Diferenciar medidas y productos confirmados |
| Cambio de pared o ambiente | Escena propia o fondo vacío generado e integración posterior del original | Perspectiva, luz, reflejos y escala |
| Recorrido espacial | Blender con geometría de pared, plano de la obra y cámara real | Paralaje, orientación y fidelidad del color |
| Animación conceptual | Animar elementos externos al cuadro y cerrar con vista fiel | Separar interpretación artística de producto real |

Antes de elegir, verificá el ejecutable, dependencias y acceso real. Para una prueba de capacidad hacé un render breve con patrón sintético. Anotá herramienta, versión, costo, resultado y límites. La presencia de un plugin no prueba que genere MP4. Priorizá recursos locales adecuados al pedido.

## Maqueta local

Desde la carpeta de la skill, usá Python 3, FFmpeg con libx264 y drawtext, FFprobe y Pillow para medir textos opcionales. En Windows los tipos de prueba son Georgia y Arial. Con otras fuentes pasá --serif y --sans con las rutas autorizadas. Valores gráficos provisorios.

```powershell
python scripts/reel.py crear "D:\Trabajo\obra.jpg" "D:\Trabajo\reel-v01.mp4" --titulo "¿En qué pared lo pondrías?" --cierre "Consultá las medidas" --segundos 8 --movimiento alejar
python scripts/reel.py verificar "D:\Trabajo\reel-v01.mp4"
```

Usá rutas reales y una carpeta de salida existente. Acepta JPG o PNG frontal opaco en sRGB con píxeles cuadrados. Convertí perfiles o transparencias de forma controlada en una copia cuando sea necesario. Salida silenciosa H.264 vertical, 1080 × 1920 a 30 fps. Admite 4 a 30 segundos, acercar, alejar o fijo y colores --fondo y --tinta en seis dígitos hexadecimales sin numeral. Dejá los textos sin especificar si vas a rotular después. Evita sobrescribir un MP4. El comando verificar también sirve para decodificar un video vertical creado con otro editor y listar sus pistas. No comprueba fidelidad visual, mezcla, licencias ni requisitos de publicación.

## Ambiente ilustrativo

Ejemplo de prompt para el fondo, adaptado luego al estilo elegido

> Fotografía vertical de un living con una pared lisa completamente vacía sobre un sillón. Cámara frontal a media altura, verticales rectas, luz lateral suave desde la izquierda. Reservar libre el centro de la pared, sin cuadros, láminas, marcos, marcas ni texto. Mantener el encuadre y los muebles entre variantes.

Integrá por separado el original, ajustando sus cuatro vértices a un plano coherente con su relación de aspecto. Aplicá sombra por fuera y solo si corresponde. No regeneres la obra, no inviertas su orientación ni modifiques el color para que combine. Si una referencia mide L centímetros y ocupa P píxeles en el mismo plano frontal, una obra de ancho A ocupa A × P / L píxeles. En perspectiva calibrá el plano. Sin referencia fiable, indicá «Ambientación ilustrativa, escala orientativa». No uses muebles de tamaño supuesto para afirmar escala real.

## Control de entrega

1. Compará original y fotogramas de inicio, mitad, cortes y cierre. Revisá bordes, proporción, firma, dominantes de color, texto y consistencia del ambiente.
2. Decodificá el archivo entero. Reproducilo completo cuando sea posible. Observá saltos y parpadeos. Escuchá la mezcla si existe y verificá derechos comerciales, niveles y sincronización. Diferenciá reproducción, decodificación e inspección parcial.
3. Probá lectura a tamaño de celular, zonas cubiertas por controles y recorte de portada. Verificá requisitos actuales si se va a publicar. No declares prueba en teléfono real a partir de una simulación.
4. Señalá los límites de la revisión. Si hay una falla, corregí y repetí la prueba. Entregá versiones identificables y el texto listo para usar.
