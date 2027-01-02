# Brightfall · Piano di sviluppo

Questa è la versione da aggiornare mentre si lavora. Mappe, nemici, comandi, sistemi, asset e motivazioni sono in [Piano_di_sviluppo.pdf](Piano_di_sviluppo.pdf).

**Taglie:** S = 1 punto, M = 3, L = 8. Sono pesi relativi, non ore. **Totale:** 112 attività, 384 punti. **Demo** (F0-F4): 152 punti.

| Fase | Obiettivo | Punti |
| --- | --- | --- |
| F0 · Basi solide | Il prototipo regge più scene e più nemici senza rompersi. | 13 |
| F1 · Sopravvivere all'arena | Un duello che si può perdere, ripetere e vincere. | 31 |
| F2 · Aprire il cancello della foresta | Il primo enigma e il primo viaggio tra due luoghi. | 33 |
| F3 · Il dungeon contro il Guardiano | Si ottiene la Forza e la si usa per vincere. | 38 |
| F4 · Ritrovare la strada | La prima spedizione completa: una demo. | 37 |
| F5 · Strumenti per crescere | Ciò che serve a costruire le altre regioni più in fretta. | 36 |
| F6 · Cimitero delle Ombre | La Sfera di luce rivela ciò che è nascosto. | 45 |
| F7 · Isola dei Pirati | Il Rampino cambia il modo di muoversi. | 44 |
| F8 · Castello in Rovina | Le bombe aprono muri, lo scudo apre corridoi. | 43 |
| F9 · Dungeon di Cristallo | Tutte le abilità insieme, fino al finale. | 37 |
| F10 · Rifinitura e uscita | Un gioco finito, non solo completo. | 27 |

## Decisioni da prendere

- [ ] **D1** Quale stile per i personaggi? *Consiglio:* Bruma. Il cappuccio si riconosce subito dalla camera di gioco e allontana l'eroe da Link. Usa la stessa gerarchia, quindi le animazioni restano valide, ma le misure di cassa e scudo vanno riprovate. (prima di F1)
- [ ] **D2** L'aggancio del bersaglio serve? *Consiglio:* Provarlo in F1 con tre nemici. Se chi gioca non lo usa, si toglie. (fine F1)
- [ ] **D3** Quando si salva? *Consiglio:* Automatico a checkpoint, portali e obelischi: meno stati strani da gestire. (prima di F2.3)
- [ ] **D4** Su quale piattaforma? *Consiglio:* PC con tastiera e controller. Altre piattaforme solo a gioco finito. (prima di F4)
- [ ] **D5** Monete e bottega? *Consiglio:* Fuori dal piano. Se ne riparla solo se dopo la demo manca un motivo per esplorare. (dopo F4)

## F0 · Basi solide

Il prototipo regge più scene e più nemici senza rompersi.

**Si passa oltre quando:** la build per Windows parte e un duello si gioca dall'inizio alla fine senza errori in console.

- [ ] **F0.1 Build di prova per Windows** (Codice, S): l'eseguibile si avvia fuori dall'editor e il duello funziona
- [ ] **F0.2 Presa della cassa bloccata durante l'attacco** (Codice, S): non si può più attaccare con la cassa in mano (oggi lo stato Holding viene sovrascritto a fine colpo)
- [ ] **F0.3 Niente fuoco amico tra nemici** (Codice, S): due nemici vicini attaccano senza ferirsi: Utils.AttackHitBox controlla la fazione
- [ ] **F0.4 Lampeggio dei colpi corretto** (Codice, S): colpi ravvicinati non si sovrappongono: StopCoroutine riceve la coroutine salvata, non una nuova
- [ ] **F0.5 Casse che non si spostano al contatto** (Codice, S): camminando contro una cassa resta ferma; si muove solo se presa
- [ ] **F0.6 Dati degli oggetti in file separati** (Codice, S): ConsumableItemDataSO, WeaponItemDataSO e KeyItemDataSO si creano dal menu; Item è una classe C# normale
- [ ] **F0.7 Avvio unico per input, inventario e stato** (Codice, M): si ricarica la scena due volte senza doppioni né eventi rimasti agganciati
- [ ] **F0.8 Test Play Mode dello scudo** (Test, M): i casi a 49°, 50° e 51° passano in automatico
- [ ] **F0.9 Scelta dello stile dei personaggi** (Arte, S): un solo kit è quello ufficiale: decisione D1

## F1 · Sopravvivere all'arena

Un duello che si può perdere, ripetere e vincere.

**Si passa oltre quando:** chi prova il gioco per la prima volta affronta tre nemici insieme e sa dire perché ha vinto o perso.

- [ ] **F1.1 Morte e respawn a un checkpoint** (Codice, M): a 0 cuori parte l'animazione die, lo schermo sfuma e si riparte con i cuori pieni
- [ ] **F1.2 Invincibilità dopo un colpo** (Codice, S): per circa 1 secondo i nemici non tolgono altri cuori
- [ ] **F1.3 Pozione che cura** (Codice, M): Heal() aggiorna i cuori; a vita piena la pozione resta nell'inventario
- [ ] **F1.4 Slot rapido per i consumabili** (UI, M): icona, quantità e tasto a schermo; si usa e si cambia oggetto in tempo reale
- [ ] **F1.5 Stati dei nemici** (Codice, M): attesa, inseguimento, preparazione, attacco, recupero, stordito, morto; si parte dal tuo enemystates.txt
- [ ] **F1.6 Finestra di colpo più lunga** (Codice, M): un bersaglio che entra a metà fendente viene colpito, una volta sola
- [ ] **F1.7 Nemici che accerchiano** (Codice, M): tre nemici occupano posizioni diverse e attaccano uno alla volta
- [ ] **F1.8 Aggancio del bersaglio** (Codice, M): l'eroe guarda il nemico e gli gira intorno; provato con e senza prima di tenerlo
- [ ] **F1.9 Spadaccino** (Nemici, M): affondo preparato in modo visibile, che colpisce solo nel momento dell'affondo
- [ ] **F1.10 Morte dei nemici e oggetti lasciati** (Codice, S): animazione, effetto e possibile cuore o pozione
- [ ] **F1.11 Niente soste in testa ai nemici** (Codice, S): saltandoci sopra si scivola via (IgnoreCollision da verificare)
- [ ] **F1.12 Impatto dei colpi** (Audio, M): breve fermo immagine, scossa leggera e suoni di fendente, colpo, parata e danno
- [ ] **F1.13 Pausa** (UI, S): si mette in pausa, si riprende e si riparte dal checkpoint con tastiera e controller

## F2 · Aprire il cancello della foresta

Il primo enigma e il primo viaggio tra due luoghi.

**Si passa oltre quando:** dal santuario si arriva alla chiave senza toccare l'editor, e tornando indietro il mondo è come lo si è lasciato.

- [ ] **F2.1 Scene separate con caricamento** (Codice, M): santuario, foresta e dungeon si caricano con una dissolvenza
- [ ] **F2.2 Portale nei due sensi** (Codice, M): si arriva davanti al portale giusto, rivolti dalla parte giusta
- [ ] **F2.3 Stato del mondo** (Codice, L): porte, casse del tesoro e oggetti hanno un ID unico e restano come sono stati lasciati tra le scene
- [ ] **F2.4 Attivatori e meccanismi** (Codice, M): pedana o leva comandano cancello o ponte solo collegandoli nell'Inspector
- [ ] **F2.5 Pedana e cancello** (Livelli, S): scendendo si richiude; con una cassa sopra resta aperto
- [ ] **F2.6 Chiave e porta chiusa** (Codice, S): la porta riconosce il keyID e consuma la chiave
- [ ] **F2.7 Forziere** (Codice, S): si apre una volta sola e mostra cosa contiene
- [ ] **F2.8 Ripristino delle casse** (Codice, S): una cassa caduta o incastrata torna al suo posto: l'enigma non si blocca mai
- [ ] **F2.9 Camera per stanza** (Codice, M): resta nei limiti della stanza e i muri davanti all'eroe diventano trasparenti
- [ ] **F2.10 Cartelli e dialoghi semplici** (UI, M): una finestra di testo che avanza con il tasto Interagisci
- [ ] **F2.11 Foresta in forme semplici** (Livelli, M): ingresso con il masso, giro lungo ed entrata del dungeon
- [ ] **F2.12 Dungeon, stanze 1-4, in forme semplici** (Livelli, M): dal primo scontro alla porta chiusa, che per ora si apre su una sala vuota

## F3 · Il dungeon contro il Guardiano

Si ottiene la Forza e la si usa per vincere.

**Si passa oltre quando:** il Guardiano si batte solo capendo il trucco del masso, e chi prova il gioco ci arriva senza suggerimenti.

- [ ] **F3.1 Sistema delle abilità** (Codice, M): ogni abilità si sblocca una volta e può essere interrogata da porte, oggetti e nemici
- [ ] **F3.2 Forza** (Codice, M): si sollevano anche i massi, più lenti da portare delle casse
- [ ] **F3.3 Momento dell'abilità ottenuta** (UI, S): posa, suono, nome e una riga che spiega il tasto
- [ ] **F3.4 Sputasemi** (Nemici, M): lancia proiettili lenti che lo scudo ferma e dietro un masso non arrivano
- [ ] **F3.5 Dungeon, stanze 5-7, in forme semplici** (Livelli, M): enigma con il masso, scontro con ripari, arena del Guardiano
- [ ] **F3.6 Comportamento del Guardiano** (Nemici, L): caccia, preparazione visibile, carica dritta, stordimento, sconfitta
- [ ] **F3.7 Carica contro il masso** (Nemici, M): se lo colpisce, il masso si rompe e il Guardiano resta scoperto per pochi secondi
- [ ] **F3.8 Massi che ricompaiono** (Livelli, S): nell'arena c'è sempre un modo per vincere
- [ ] **F3.9 Barra della vita del boss** (UI, S): appare all'inizio dello scontro e sparisce alla fine
- [ ] **F3.10 Checkpoint prima del boss** (Livelli, S): si ritenta lo scontro in pochi secondi
- [ ] **F3.11 Modello e animazioni del Guardiano** (Arte, L): preparazione, carica e stordimento si distinguono dalla camera di gioco
- [ ] **F3.12 Musica e suoni del boss** (Audio, M): un brano e i suoni di preparazione, impatto e stordimento

## F4 · Ritrovare la strada

La prima spedizione completa: una demo.

**Si passa oltre quando:** cinque persone finiscono la demo e almeno tre si ricordano da sole del masso all'ingresso.

- [ ] **F4.1 Scorciatoia dell'ingresso** (Livelli, S): con la Forza si solleva il primo masso e il passaggio resta aperto
- [ ] **F4.2 Frammento di luce** (Codice, S): si ottiene dal Guardiano e si porta al santuario
- [ ] **F4.3 Primo obelisco acceso** (Arte, M): una breve scena cambia luce e musica del santuario
- [ ] **F4.4 Salvataggio su file** (Codice, L): chiudendo e riaprendo il gioco obelisco, scorciatoia, oggetti e cuori sono come prima
- [ ] **F4.5 Menu principale** (UI, M): Nuova partita, Continua, Opzioni, Esci
- [ ] **F4.6 Opzioni** (UI, M): volumi separati, schermo intero, risoluzione, vibrazione
- [ ] **F4.7 Veste grafica di santuario, foresta e dungeon** (Arte, L): i blocchi provvisori sono sostituiti e i percorsi si leggono come prima
- [ ] **F4.8 Musica e ambiente** (Audio, M): tre brani (santuario, foresta, dungeon) e suoni di passi, porte e natura
- [ ] **F4.9 Prova con cinque persone** (Test, M): si osserva in silenzio e si annota dove si fermano
- [ ] **F4.10 Correzione dei tre problemi più gravi** (Test, M): una seconda prova conferma che sono risolti
- [ ] **F4.11 Build della demo** (Codice, S): una versione scaricabile che altri possono giocare

---

*Dopo la demo: queste attività si spezzano in passi più piccoli quando la fase comincia.*

## F5 · Strumenti per crescere

Ciò che serve a costruire le altre regioni più in fretta.

**Si passa oltre quando:** una stanza nuova, con nemici e un enigma, si monta usando solo prefab già pronti.

- [ ] **F5.1 Bilancio dopo la demo** (Test, S): si decide quali regioni tenere, in base alla velocità misurata
- [ ] **F5.2 Kit modulare delle stanze** (Livelli, M): muri, porte, scale e bordi si agganciano a una griglia comune
- [ ] **F5.3 Nemici per stanza** (Codice, M): compaiono entrando e seguono una regola chiara al ritorno
- [ ] **F5.4 Scelta dell'abilità attiva** (UI, M): con più abilità si cambia quella in uso senza aprire menu
- [ ] **F5.5 Schermata dell'inventario** (UI, L): uno slot per l'arma, uno per lo scudo, liste di consumabili e oggetti chiave
- [ ] **F5.6 Cambio arma** (Codice, M): danno e portata arrivano dai dati dell'arma nel weaponHolder, non più dal 5 fisso nel codice
- [ ] **F5.7 Mappa di gioco** (UI, L): mostra regioni aperte, stanze visitate e posizione
- [ ] **F5.8 Personaggi del santuario** (Arte, M): due o tre abitanti cambiano frasi a ogni obelisco acceso
- [ ] **F5.9 Frammenti di cuore** (Codice, S): raccolti in numero fisso aggiungono un cuore
- [ ] **F5.10 Testi in italiano e inglese** (Codice, M): nessuna frase è scritta nel codice

## F6 · Cimitero delle Ombre

La Sfera di luce rivela ciò che è nascosto.

**Si passa oltre quando:** la Sfera si usa in un enigma, in uno scontro e in un luogo già visitato.

- [ ] **F6.1 Sfera di luce** (Codice, L): illumina davanti all'eroe e rivela oggetti e segni
- [ ] **F6.2 Enigma delle lapidi** (Livelli, M): i segni rivelati danno l'ordine delle cripte; l'errore azzera la sequenza
- [ ] **F6.3 Ombra** (Nemici, M): si può colpire solo mentre è illuminata
- [ ] **F6.4 Scheletro con scudo** (Nemici, M): para i colpi frontali: va aggirato
- [ ] **F6.5 Mappa e dungeon in forme semplici** (Livelli, L): giocabili dall'inizio al boss
- [ ] **F6.6 Custode delle Cripte** (Nemici, L): boss che si nasconde e va scoperto con la luce
- [ ] **F6.7 Ritorni con la Sfera** (Livelli, S): un segreto nella foresta e uno nel santuario
- [ ] **F6.8 Veste grafica e audio** (Arte, L): regione riconoscibile già dalla prima schermata
- [ ] **F6.9 Prova e correzioni** (Test, M): tre persone completano la regione

## F7 · Isola dei Pirati

Il Rampino cambia il modo di muoversi.

**Si passa oltre quando:** il Rampino si usa in un enigma, in uno scontro e in un luogo già visitato.

- [ ] **F7.1 Rampino** (Codice, L): si aggancia ai punti validi e tira l'eroe; tira a sé oggetti e nemici leggeri
- [ ] **F7.2 Cadute in acqua** (Codice, S): si torna all'ultimo bordo sicuro perdendo al massimo un cuore
- [ ] **F7.3 Bombarolo** (Nemici, M): lancia bombe ad arco con un segnale a terra dove cadranno
- [ ] **F7.4 Granchio corazzato** (Nemici, M): il Rampino lo ribalta e scopre il punto debole
- [ ] **F7.5 Relitti e dungeon in forme semplici** (Livelli, L): percorsi da un relitto all'altro fino al boss
- [ ] **F7.6 Scorciatoia verso il molo** (Livelli, S): una volta aperta resta aperta
- [ ] **F7.7 Capitano** (Nemici, L): boss che cambia piattaforma e obbliga a inseguirlo
- [ ] **F7.8 Ritorni con il Rampino** (Livelli, S): un passaggio nella foresta e uno nel cimitero
- [ ] **F7.9 Veste grafica e audio** (Arte, L): acqua, relitti e musica della regione
- [ ] **F7.10 Prova e correzioni** (Test, M): tre persone completano la regione

## F8 · Castello in Rovina

Le bombe aprono muri, lo scudo apre corridoi.

**Si passa oltre quando:** bombe e scudo orientato servono entrambi in un enigma, in uno scontro e in un luogo già visitato.

- [ ] **F8.1 Bombe** (Codice, M): si posano e si lanciano, feriscono anche l'eroe; dove servono se ne trovano sempre
- [ ] **F8.2 Muri crepati** (Livelli, S): si riconoscono a colpo d'occhio e restano aperti
- [ ] **F8.3 Corridoi sotto tiro** (Livelli, M): i dardi si attraversano tenendo lo scudo nella direzione giusta
- [ ] **F8.4 Balestriere** (Nemici, M): tiene la distanza; lo scudo rimanda indietro i suoi dardi
- [ ] **F8.5 Cavaliere corazzato** (Nemici, M): immune alla spada finché una bomba non rompe l'armatura
- [ ] **F8.6 Castello e dungeon in forme semplici** (Livelli, L): giocabili dall'inizio al boss
- [ ] **F8.7 Sire del Castello** (Nemici, L): boss che alterna dardi da deviare e armatura da rompere
- [ ] **F8.8 Ritorni con le bombe** (Livelli, M): un muro crepato in ogni regione precedente; quello del cimitero nasconde un corridoio di dardi
- [ ] **F8.9 Veste grafica e audio** (Arte, L): rovine, interni e musica della regione
- [ ] **F8.10 Prova e correzioni** (Test, M): tre persone completano la regione

## F9 · Dungeon di Cristallo

Tutte le abilità insieme, fino al finale.

**Si passa oltre quando:** il boss finale si vince usando quello che si è imparato, senza meccaniche nuove.

- [ ] **F9.1 Apertura del quinto portale** (Codice, S): si attiva quando i quattro obelischi sono accesi
- [ ] **F9.2 Punti di aggancio nascosti** (Codice, M): la Sfera li rivela e il Rampino li usa
- [ ] **F9.3 Sentinella di cristallo** (Nemici, M): cambia debolezza tra le abilità già note
- [ ] **F9.4 Stanze combinate** (Livelli, L): ogni stanza chiede due abilità insieme
- [ ] **F9.5 Boss finale** (Nemici, L): tre fasi; dagli attacchi si scappa con i punti di aggancio nascosti
- [ ] **F9.6 Finale e titoli di coda** (Arte, M): il quinto obelisco si accende e il santuario cambia
- [ ] **F9.7 Veste grafica e audio** (Arte, L): cristalli, riflessi, brano finale
- [ ] **F9.8 Prova e correzioni** (Test, M): tre persone finiscono il gioco

## F10 · Rifinitura e uscita

Un gioco finito, non solo completo.

**Si passa oltre quando:** una partita intera dall'inizio ai titoli di coda senza blocchi, su un PC diverso dal tuo.

- [ ] **F10.1 Partite complete** (Test, M): tre partite intere senza punti in cui si resta bloccati
- [ ] **F10.2 Bilanciamento** (Test, M): cuori, danni e pozioni regolati sulle prove, non a sensazione
- [ ] **F10.3 Accessibilità** (UI, M): tasti riassegnabili, testo più grande, scossa e sfocatura disattivabili
- [ ] **F10.4 Icone dei comandi** (UI, M): cambiano tra tastiera e controller in base a cosa si usa
- [ ] **F10.5 Prestazioni** (Codice, M): 60 fotogrammi al secondo stabili sul PC di riferimento che scegli
- [ ] **F10.6 Passata finale sull'audio** (Audio, L): volumi coerenti e nessuna azione importante senza suono
- [ ] **F10.7 Pagina del gioco e trailer** (Arte, M): immagini, descrizione e un video di un minuto
- [ ] **F10.8 Licenze e build finale** (Codice, S): crediti e licenze di ogni asset esterno verificati

## Idee nuove

Da valutare solo a fine fase.

- 
