using UnityEngine;

public class Player : MonoBehaviour{
    public enum PlayerState { 
        Idle,
        Moving,
        Attacking,
        Jumping,
        Shielding,
        Holding
    }

    public static Player Instance; // Per singleton pattern

    // Per accedere dall'esterno grazie al singleton ai vari script del player
    [HideInInspector] public PlayerController playerController;
    [HideInInspector] public PlayerCombat playerCombat;
    [HideInInspector] public PlayerHealth playerHealth;
    [HideInInspector] public PlayerInteract playerInteract;

    // altri...

    public PlayerState PlayerCurrentState;

    private Animator anim;
    public Animator PlayerAnimator() => anim; // In modo da evitare di richiamarlo in ogni script

    private void Awake() {
        // metto in awake tanto si fa riferimento all'oggetto stesso
        playerController = GetComponent<PlayerController>();
        playerCombat = GetComponent<PlayerCombat>();
        playerHealth = GetComponent<PlayerHealth>();
        playerInteract = GetComponent<PlayerInteract>();

        anim = GetComponent<Animator>();

        PlayerCurrentState = PlayerState.Idle; // Di default in idle

        if (Instance == null) { // Solo se non ho gia' un istanza
            Instance = this;
            return;
        }
        Destroy(gameObject); // In modo da evitare di avere 2 istanze
    }
}
