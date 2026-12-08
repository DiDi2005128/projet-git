# projet-git

## Traitement par lot

`POST /lot` applique une opération à chaque élément de `valeurs`. Les opérations disponibles sont `factorielle`, `est_premier`, `inverser`, `compter_voyelles` et `est_palindrome`.

```json
{
  "operation": "factorielle",
  "valeurs": [3, 5, -1]
}
```

La réponse contient un résultat ou un message d'erreur pour chaque valeur. Une erreur sur une valeur ne bloque pas le traitement des autres. Une opération inconnue renvoie HTTP 400. `pgcd` n'est pas proposé ici, car il nécessite deux nombres en entrée.
