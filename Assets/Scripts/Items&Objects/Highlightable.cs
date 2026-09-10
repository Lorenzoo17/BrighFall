using UnityEngine;

public interface IHighlightable {
    void SetHighlight(bool value);
}

public class Highlightable : MonoBehaviour, IHighlightable {

    [SerializeField] private Material outlineMaterial;

    private Renderer rend;
    private Material[] originalMaterials;

    private void Awake() {
        if (!TryGetComponent<Renderer>(out Renderer r)) return;

        rend = GetComponent<Renderer>();
        originalMaterials = rend.materials;
    }

    public void SetHighlight(bool value) {
        if (outlineMaterial == null || rend == null) return;

        if (value) {
            // Aggiunge l’outline come materiale extra
            Material[] mats = new Material[originalMaterials.Length + 1];
            originalMaterials.CopyTo(mats, 0);
            mats[mats.Length - 1] = outlineMaterial;

            rend.materials = mats;
            Debug.Log("aggiunto outline");
        }
        else {
            // Ripristina i materiali originali
            rend.materials = originalMaterials;
        }
    }
}
