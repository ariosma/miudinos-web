# Despregue en Dinahosting

Sube por FTPS o que hai en `main`, con copia de seguridade antes e comprobación despois.

```sh
export DINAHOSTING_HOST=… DINAHOSTING_USER=…
read -s DINAHOSTING_PASSWORD && export DINAHOSTING_PASSWORD

python3 despregue/despregar.py probar                 # só le e amosa o plan
python3 despregue/despregar.py despregar --confirmo   # copia, sube e verifica
python3 despregue/despregar.py volver <copia> --confirmo
```

- Só sube os ficheiros da web que cambiaron desde a versión en produción (`--desde`, por defecto a etiqueta `produccion-dinahosting-anterior-2026-12-29`).
- Antes de escribir descarga unha copia completa do servidor en `~/Backups/miudinos-dinahosting/`.
- Non borra nada nin toca `.htaccess`, `.well-known`, `cgi-bin`, `js/` ou `nadal/`.
- Ao rematar compara a web pública, byte a byte, co que hai en GitHub.

O contrasinal non se garda no repositorio.
