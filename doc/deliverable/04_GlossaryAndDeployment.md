# 1) Glossary / Class Diagram

![](../../data/img/class-diagram.png)

#### Note
- È stata valutata l'idea di inserire esplicitamente i campi statoStatistica e categoriaStatistica per riflettere le diverse analisi richieste dal Comune (es. segnalazioni per tipologia o stato). Tuttavia, si è scelto di mantenere la classe Statistiche snella per non complicare eccessivamente la visualizzazione del diagramma, assumendo che tali parametri siano gestiti a livello logico o di query
    - La distinzione tramite ereditarietà tra Statistiche (pubbliche) e StatistichePrivate (per amministratori) riflette la necessità di analisi avanzate riservate
- Abbiamo ritenuto non necessario inserire classi aggiuntive (come "Mittente" o "Destinatario") tra Utente, Messaggio e OperatoreComunale, l'uso di relazioni dirette invia/riceve evita ridondanze strutturali, garantendo comunque la comunicazione bidirezionale richiesta per chiarimenti e aggiornamenti
- La classe AggiornamentoStato è stata modellata per includere l'attributo motivazione, questo per gestire i casi di segnalazioni "Respinte" (Rejected), dove il sistema deve comunicare al cittadino la ragione specifica del rifiuto

---

# 2) Deployment Diagram

Attach your deployment diagram as an image under `../data/img/` and link it here:

- `![](../data/img/deployment-diagram.png)`

Also, make sure to include the JSON source file downloaded from the UML Modeler used to draw the diagram in the `../data/` folder (for example `deployment-diagram.json`).
