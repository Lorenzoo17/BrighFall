# Brightfall · Bruma

Variante del kit in `Art` per valutare proporzioni, colori e animazioni prima di intervenire sui prefab. Tutti i file di questa proposta restano fuori da `Assets`.

## Guarda i modelli

- Apri [Bruma.html](Preview/Bruma.html) in un browser con WebGL 2. Il file è autonomo. Trascina per ruotare e usa la rotella per lo zoom. Scegli Volpe o Porcino per le singole azioni. La scheda Scena di prova permette di confrontare le inclinazioni di 80° e 45°.
- Apri [Bruma.blend](Bruma.blend) con Blender 5.3 e premi **Spazio**. La sequenza dura otto secondi a 60 fps. I marcatori indicano le azioni dell'eroe. Con **0 sul tastierino** esci dalla vista della camera e puoi esplorare gli oggetti dietro i personaggi. Il prato è nascosto nella raccolta Oggetti.
- Le tavole [Volpe](Preview/Volpe.png), [Porcino](Preview/Porcino.png), [Oggetti](Preview/Oggetti.png) e [Azioni](Preview/Azioni.png) mostrano render delle mesh. Le due viste dell'arena sono ricostruzioni Blender con illuminazione e inquadratura proprie.

## Animazioni

I pezzi rigidi seguono la gerarchia di trasformazioni dei prefab. Le azioni Blender con prefisso `Hero_` e `Beast_` contengono le curve campionate dai file in `Assets/Animations`. Le due azioni `Bruma_` le concatenano per l'anteprima.

| Fotogramma | Eroe | Clip di origine |
| --- | --- | --- |
| 1 | Idle | idle |
| 81 | Walk | walk |
| 161 | Jump | drive su idle, con arco verticale simulato |
| 209 | Attack | attack-melee-right |
| 246 | Shield | holding-left con scudo alzato |
| 316 | Interact | interact-right |
| 366 | Grabbing | pick-up a velocità doppia |
| 376 | Holding | holding-both su walk |
| 456 | Idle | idle |

Porcino usa le clip `idle`, `run` e `attack` di Animals. Le sovrapposizioni e i passaggi tra clip sono dimostrativi. La simulazione di Unity, gli eventi del controller, gli effetti e le collisioni restano da provare in Play Mode.

## Prima di integrare

La cassa trasportata è una copia visiva al 74% centrata fra le mani, solidale al nodo root. La cassa a terra mantiene il lato di 0,5 unità. Occorre decidere dimensioni e posizione definitive rispetto a GrabPoint. Verificare anche la distanza dello scudo dal terreno durante il fendente e lo spazio occupato dal cappuccio. Per Item_test è stata scelta una pozione.

In `Source`, `woodland.py` definisce le varianti dei modelli, `rigs.py` abbina i movimenti e `export_kit.py` rigenera il file Blender e il visualizzatore. La rigenerazione sovrascrive i due file, quindi salva le modifiche manuali in una copia. `verify.py` riapre il file e confronta le trasformazioni delle 11 azioni con i campioni inclusi nel visualizzatore.
