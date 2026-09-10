using UnityEngine;

public class CameraFollow : MonoBehaviour {

    [SerializeField] private Vector3 cameraOffset;
    [SerializeField] private Vector3 cameraRotation;
    [SerializeField] private float interpolationValue;

    [SerializeField] private Transform playerTransform;

    private void Awake() {
        // transform.rotation = Quaternion.Euler(cameraRotation); // Rotazione desiderata
    }

    private void Start() {
        // Metto in start in quanto fa riferimento ad altro oggetto
    }

    private void LateUpdate() {
        if (playerTransform == null) return;
        Vector3 desiredPosition = playerTransform.position + cameraOffset;

        transform.position = Vector3.Lerp(transform.position, desiredPosition, interpolationValue * Time.deltaTime);

        // Per ora qui per cambiarla comodamente
        transform.rotation = Quaternion.Euler(cameraRotation); // Rotazione desiderata
    }
}
