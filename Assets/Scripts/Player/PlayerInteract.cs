using UnityEditor.SearchService;
using UnityEngine;

public class PlayerInteract : MonoBehaviour {

    [SerializeField] private Transform grabPoint;
    [SerializeField] private Transform interactionPointOrigin; 
    [SerializeField] private float checkInteractionRadius;

    [SerializeField] private GrabbableObject currentGrabbableObject;
    private IInteractable currentInteractable;     // Oggetto interagibile
    private IHighlightable currentHighlightable;   // Script highlight dell'oggetto

    [SerializeField] private LayerMask releaseMask;

    public Transform GetGrabPoint() => grabPoint;
    public void SetGrabbableObject(GrabbableObject obj) => currentGrabbableObject = obj;


    private void Update() {
        HandleHightlight();
    }

    public void Interaction() { // Richiamato in InputManager (alla pressione del tasto interazione)
        if (currentGrabbableObject == null) { // se non sto grabbando niente
            if (currentInteractable != null) // se c'e' qualcosa nei dintorni
                currentInteractable.OnInteract(this); // interagisco -> se GrabbableObject richiama TryGrab, altrimenti se Pickupable fa altro
        }
        else {
            TryGrab(currentGrabbableObject); // vedo se posso rilasciarlo
        }
    }

    private void HandleHightlight() {
        GameObject obj = CheckInteraction(); // estrapolo oggetto interagibile piu' vicino al player

        // se obj != null -> aggiorno con oggetto, altrimenti vuol dire che il player si e' spostato -> null
        IInteractable interactable = obj != null ? obj.GetComponentInParent<IInteractable>() : null;
        IHighlightable highlight = obj != null ? obj.GetComponentInParent<IHighlightable>() : null;

        // Se è cambiato l'oggetto evidenziato
        if (highlight != currentHighlightable) {
            // disattiva highlight precedente
            if (currentHighlightable != null)
                currentHighlightable.SetHighlight(false);

            currentInteractable = interactable; // imposto attuale oggetto interagibile
            currentHighlightable = highlight;

            // attiva highlight nuovo
            if (currentHighlightable != null)
                currentHighlightable.SetHighlight(true);
        }
    }

    private GameObject CheckInteraction() {
        // collider che rappresenta insieme di oggetti attorno al player
        Collider[] colliders = Physics.OverlapSphere(grabPoint.position, checkInteractionRadius); 

        float closestDistance = Mathf.Infinity;
        GameObject closestObject = null;

        // tra i collider
        foreach (Collider collider in colliders) {
            if (!collider.TryGetComponent<IInteractable>(out IInteractable interactable)) // se non e' interagibile skippo
                continue;
            // se interagibile, estraggo quello piu' vicino al player
            float distance = Vector3.Distance(transform.position, collider.transform.position);
            if(distance < closestDistance) {
                closestDistance = distance;
                closestObject = collider.gameObject;
            }
        }

        return closestObject; // oggetto interagibile piu' vicino al player
    }

    public void TryGrab(GrabbableObject obj) {
        // check su currentstate qui se non puo' grabbare in certe situzioni

        if (currentGrabbableObject != null) { // Se ho gia' qualcosa

            if (CanReleaseObject()) {
                // riattivo visualizzazione di weapon e shield
                Player.Instance.playerCombat.HideWeaponAndShield(false);
                // rilascio
                obj.Release();
                currentGrabbableObject = null;
                Player.Instance.PlayerAnimator().SetBool("isGrabbing", false);

                Player.Instance.PlayerCurrentState = Player.PlayerState.Idle; // Idle, poi cambia in base ad azione
            }

            return;
        }

        // prendo oggetto e lo assegno alla variabile
        obj.Grab(grabPoint);
        currentGrabbableObject = obj;
        Player.Instance.PlayerCurrentState = Player.PlayerState.Holding; // Cambio stato
        Player.Instance.PlayerAnimator().SetBool("isGrabbing", true);

        // blocco visualizzazione di weapon e shield
        Player.Instance.playerCombat.HideWeaponAndShield(true);
    }

    private bool CanReleaseObject() {
        Vector3 releasePos = interactionPointOrigin.position;
        float releaseCheckRadius = checkInteractionRadius; // per ora stesso raggio di interazione

        Collider[] hits = Physics.OverlapSphere(releasePos, releaseCheckRadius, releaseMask); // controllo nei dintorni 
        // oggetti problematici (per ora solo mura)

        return hits.Length == 0;   // True se l'area è libera
    }

    private void OnDrawGizmos() {
        Gizmos.color = Color.blue;
        Gizmos.DrawWireSphere(interactionPointOrigin.position, checkInteractionRadius);
    }
}
