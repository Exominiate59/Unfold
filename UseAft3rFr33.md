chatbot arcade sur le port 54321
prerequis : avoir fait H34pG0t pour que le chatbot arcade soit lance

la struct ecorp_auth :
  struct ecorp_auth {
    char name[32];
    int ds_replication_get_changes_all;
  };

pour obtenir le flag il faut que auth->ds_replication_get_changes_all != 0
la commande "login" verifie ce champ et appelle dc_sync() si non-zero

la commande "id <name>" alloue auth avec malloc et copie le nom (max 31 chars)
la commande "clear" fait free(auth) MAIS ne met pas auth a NULL -> use-after-free
la commande "spn <data>" fait strdup(input + 4) -> malloc + copie

exploitation use-after-free :
  1. "id test"   -> malloc auth, auth->name = "test"
  2. "clear"     -> free(auth), mais auth pointe toujours vers la memoire liberee
  3. "spn " + 'A'*32 + '\xff\xff\xff\xff'
     -> strdup fait un malloc qui reutilise le chunk libere par free(auth)
     -> ecrit 32 'A' dans les 32 premiers bytes (ecrase name[32])
     -> ecrit 0xffffffff aux bytes 32-35 (ecrase ds_replication_get_changes_all)
  4. "login"     -> auth pointe toujours vers le chunk, maintenant ds_replication_get_changes_all = 0xffffffff != 0
     -> dc_sync() est appele, affiche le flag
