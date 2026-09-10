using UnityEngine;
using UnityEngine.InputSystem.XR;

public class PlayerController : MonoBehaviour {

    [SerializeField] private float speed;
    [SerializeField] private float rotationStep;
    [SerializeField] private float jumpForce;

    [SerializeField] private bool isGrounded;
    [SerializeField] private LayerMask whatIsGround;
    [SerializeField] private Transform groundCheck;


    private Rigidbody rb;
    private BoxCollider playerCollider;
    private Vector3 movement; // Movimento
    private Vector3 faceDirection; // In modo da guardare nell'ultima direzione dell'input dell'utente

    // Animations names
    string isWalking = "isWalking";
    string jump = "jump";

    // Potenzialmente usato in: RotateTowardsClosestEnemy() in PLayerCombat.cs, quindi al momento non implementato
    public void SetFaceDirection(Vector3 direction) {
        faceDirection = direction;
    }

    public Vector3 GetFaceDirection() => faceDirection; // usato in playerHealth.cs

    private void Awake() {
        rb = GetComponent<Rigidbody>();
        playerCollider = GetComponent<BoxCollider>();
    }

    // Update is called once per frame
    void Update() {
        // per evitare aggiornamento di movimento (va messo anche in fixedUpdate)
        if (Player.Instance.PlayerCurrentState == Player.PlayerState.Attacking ||
            Player.Instance.PlayerCurrentState == Player.PlayerState.Shielding) {

            Player.Instance.PlayerAnimator().SetBool(isWalking, false);
            return;
        };

        movement = InputManager.Instance.PlayerMovement(); // Leggo input da inputmanager

        if (movement != Vector3.zero) { // Se e' cambiata (in modo da non guardare sempre avanti quando faccio keyup)
            faceDirection = movement;
        }

        // animazione di camminata
        Player.Instance.PlayerAnimator().SetBool(isWalking, movement != Vector3.zero);

        // Setting StateMachine
        UpdateMovementState();
    }

    private void FixedUpdate() {
        // per evitare prosecuzione del movimento
        if (Player.Instance.PlayerCurrentState == Player.PlayerState.Attacking ||
            Player.Instance.PlayerCurrentState == Player.PlayerState.Shielding) return;

        GroundCheck();
        // Aggiorno posizione
        // Con rb.MovePosition ho jitter, non so perche
        // moltiplico per speed solo componente x e z, altrimenti da problemi con il salto
        rb.linearVelocity = new Vector3(movement.x * speed, rb.linearVelocity.y, movement.z * speed) ;

        // Aggiorno rotazione
        // Rotazione di rotationStep ad ogni frame (fino a raggiungere faceDirection)
        Vector3 targetDirection = Vector3.RotateTowards(transform.forward, faceDirection, rotationStep * Time.fixedDeltaTime, 0f);
        // Muovo fino a targetDirection
        rb.MoveRotation(Quaternion.LookRotation(targetDirection));
    }

    public void Jump() {
        // Non posso saltare durante attacco, parata o holding di oggetto
        if (Player.Instance.PlayerCurrentState == Player.PlayerState.Attacking ||
            Player.Instance.PlayerCurrentState == Player.PlayerState.Shielding ||
            Player.Instance.PlayerCurrentState == Player.PlayerState.Holding) return;

        if (isGrounded) {
            isGrounded = false;
            // animazione
            Player.Instance.PlayerAnimator().SetTrigger(jump);

            rb.AddForce(Vector3.up * jumpForce, ForceMode.Impulse); // Impulso verso l'alto
        }
    }

    private void GroundCheck() {
        // Calcolo isgrounded
        float groundCheckBoxHeight = 0.05f;

        Vector3 halfExtens = new Vector3(
            (playerCollider.size.x * transform.localScale.x) * 0.5f,
            groundCheckBoxHeight,
            (playerCollider.size.z * transform.localScale.z) * 0.5f
        );

        isGrounded = Physics.CheckBox(groundCheck.position, halfExtens, Quaternion.identity, whatIsGround);
    }

    private void UpdateMovementState() {
        // se sto holdango un oggetto lo stato deve rimanere holding (maggiore priorita').
        // Lo metto qui perche comunque voglio che sia attiva l'animazione di camminata delle gambe
        if(Player.Instance.PlayerCurrentState == Player.PlayerState.Holding) {
            return;
        }

        if (!isGrounded) {
            Player.Instance.PlayerCurrentState = Player.PlayerState.Jumping;
            return;
        }

        if (movement != Vector3.zero) {
            Player.Instance.PlayerCurrentState = Player.PlayerState.Moving;
        }
        else {
            Player.Instance.PlayerCurrentState = Player.PlayerState.Idle;
        }
    }


    private void OnDrawGizmosSelected() {
        if (playerCollider == null || groundCheck == null) return;

        Gizmos.color = Color.green;

        Vector3 halfExtents = new Vector3(
            (playerCollider.size.x * transform.localScale.x) * 0.5f,
            0.05f,
            (playerCollider.size.z * transform.localScale.z) * 0.5f
        );

        // Salva la matrice corrente
        Matrix4x4 oldMatrix = Gizmos.matrix;

        // Usa la stessa trasformazione del checkBox
        Gizmos.matrix = Matrix4x4.TRS(
            groundCheck.position,
            transform.rotation,
            Vector3.one
        );

        // Disegna un cubo wireframe
        Gizmos.DrawWireCube(Vector3.zero, halfExtents * 2f);

        // Ripristina la vecchia matrice
        Gizmos.matrix = oldMatrix;
    }

}
