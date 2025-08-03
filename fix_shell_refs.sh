#!/data/data/com.termux/files/usr/bin/bash

echo "Buscando y corrigiendo referencias a /system/etc/shell en ~/scripts..."

grep -rl '/system/etc/shell' ~/scripts | while read -r file; do
  echo "Modificando archivo: $file"
  cp "$file" "$file.bak"
  sed -i 's|/system/etc/shell|/system/bin/sh|g' "$file"
done

echo "Proceso completado. Se crearon archivos .bak como respaldo."
