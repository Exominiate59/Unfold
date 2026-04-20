struct {
    char password[48]; // password will be replaced in production to prevent unwanted access
    char debug_level[5];
}

chaine de 48 caracteres max

"if (!strcmp(locals.password, "<REDACTED2>") || !strcmp(locals.debug_level, "debug"))"

il faut reecrire sur le champ debug_level en mettant "debug"

type de chaine de caracteres a entrer : aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaadebug