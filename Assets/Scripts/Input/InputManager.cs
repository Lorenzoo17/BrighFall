using UnityEngine;

public class InputManager : MonoBehaviour {

    public static InputManager Instance; // Singleton -> per essere accesibile da ogni script

    private InputSystem_Actions inputActions;
    [SerializeField] private Vector2 movement;

    // Get
    public Vector2 PlayerMovement2D() => movement;
    public Vector3 PlayerMovement() {
        return new Vector3(movement.x, 0f, movement.y);
    }

    private void Awake() {
        inputActions = new InputSystem_Actions(); // Inizializzazione sistema di input

        inputActions.Player.Enable(); // Si abilita input action
        inputActions.Player.Move.performed += Move_performed;
        inputActions.Player.Move.canceled += Move_canceled;

        inputActions.Player.Jump.performed += Jump_performed;

        inputActions.Player.Attack.performed += Attack_performed;

        inputActions.Player.Shield.performed += Shield_performed;
        inputActions.Player.Shield.canceled += Shield_canceled;

        inputActions.Player.Interact.performed += Interact_performed;

        if (Instance == null) { // Solo se non ho gia' un istanza
            Instance = this;
            return;
        }
        Destroy(gameObject); // In modo da evitare di avere 2 istanze
    }

    #region Input reading

    // ----------------------------- MOVEMENT -----------------------------
    private void Move_performed(UnityEngine.InputSystem.InputAction.CallbackContext obj) {
        movement = Utils.GetQuantizedDirection(obj.ReadValue<Vector2>()); // Quantizzo -> per avere 8 direzioni anche con controller
    }

    private void Move_canceled(UnityEngine.InputSystem.InputAction.CallbackContext obj) {
        movement = Vector2.zero; // Alla cancellazione del movimento si imposta a Vector2.zero
    }

    // ----------------------------- JUMP -----------------------------

    private void Jump_performed(UnityEngine.InputSystem.InputAction.CallbackContext obj) {
        // Richiamo metodo di Jump nel player alla pressione del tasto
        Player.Instance?.playerController.Jump(); // Il "?" -> in modo che non dia errore se non c'e'
    }

    // ----------------------------- COMBAT -----------------------------

    private void Shield_performed(UnityEngine.InputSystem.InputAction.CallbackContext obj) {
        Player.Instance.playerCombat.Shield(true);
    }

    private void Shield_canceled(UnityEngine.InputSystem.InputAction.CallbackContext obj) {
        Player.Instance.playerCombat.Shield(false);

    }
    private void Attack_performed(UnityEngine.InputSystem.InputAction.CallbackContext obj) {
        Player.Instance.playerCombat.Attack();
    }

    private void Interact_performed(UnityEngine.InputSystem.InputAction.CallbackContext obj) {
        Player.Instance.playerInteract.Interaction();
    }
    // ----------------------------- X -----------------------------



    #endregion


    private void OnDisable() {
        inputActions.Player.Disable(); // Si disabilita
    }
}
