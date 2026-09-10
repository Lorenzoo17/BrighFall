using System;
using UnityEngine;
using UnityEngine.UI;

public class PlayerHealthUI : MonoBehaviour {

    [SerializeField] private GameObject fullHearhtPrefab;
    [SerializeField] private GameObject emptyHearhtPrefab;

    [SerializeField] private Transform background;
    [SerializeField] private Transform hearthsContainer;

    private void Start() {
        Player.Instance.playerHealth.OnHealthChanged += OnPlayerHealthChange;

        UpdateUI();
    }

    private void OnPlayerHealthChange(object sender, EventArgs e) {
        UpdateUI();
    }

    private void ClearUI() {
        // distruggo tutti i gameobject
        foreach (Transform hearth in hearthsContainer.transform) {
            Destroy(hearth.gameObject);
        }
    }

    private void UpdateUI() {
        ClearUI(); // pulizia UI

        int playerHealth = (int)Player.Instance.playerHealth.GetMaxHealth();
        int currentPlayerHealth = (int)Player.Instance.playerHealth.GetCurrentHealth();

        // Dimensione background proporzionale a numero di cuori
        float backgroundSizeX = 40 + 60 * playerHealth;
        float backgroundSizeY = 70f;
        background.GetComponent<RectTransform>().sizeDelta = new Vector2(backgroundSizeX, backgroundSizeY);

        for(int i = 0; i < playerHealth; i++) {
            GameObject hearth= null;
            if(i < currentPlayerHealth) {
                hearth = Instantiate(fullHearhtPrefab);
            }
            else {
                hearth = Instantiate(emptyHearhtPrefab);
            }
            hearth.transform.SetParent(hearthsContainer, false);
        }
    }
}
