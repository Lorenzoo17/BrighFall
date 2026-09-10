using UnityEngine;

public class GrabbableObject : MonoBehaviour, IInteractable {

    [SerializeField] private bool debug;

    private Rigidbody rb;
    private void Awake() {
        rb = this.GetComponent<Rigidbody>();
    }

    public void OnInteract(PlayerInteract playerInteract) {
        playerInteract.TryGrab(this);
    }

    public void Grab(Transform grabPoint) {
        if (debug) Debug.Log("Grabbed : " + this.gameObject.name);
        rb.linearVelocity = Vector3.zero;
        rb.angularVelocity = Vector3.zero;

        rb.isKinematic = true;

        Utils.DisableCollision(this.GetComponent<Collider>(), Player.Instance.gameObject.GetComponent<Collider>());

        transform.SetParent(grabPoint); // imposto come parent grabpoint
        // imposto posizione e velocita' lineare e angolare a 0
        transform.localPosition = Vector3.zero;
        transform.localRotation = Quaternion.Euler(Vector3.zero);
    }
    public void Release() {
        rb.isKinematic = false;

        if (debug) Debug.Log("Released : " + this.gameObject.name);

        Utils.EnableCollision(this.GetComponent<Collider>(), Player.Instance.gameObject.GetComponent<Collider>());

        transform.SetParent(null); 
    }
}
