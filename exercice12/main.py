import os
from selenium import webdriver
from search_page import SearchPage
import time

driver = webdriver.Chrome()
search_page = SearchPage(driver)

def run_scenario(search_term):
    """Exécute la recherche et génère un rapport spécifique pour un terme donné."""
    try:
        print(f"\n--- Démarrage du scénario : {search_term.upper()} ---")
        search_page.open()
        
        assert search_page.is_form_ready(), f"Le formulaire n'est pas prêt pour {search_term}"

        search_page.search_for(search_term)
        search_page.wait_for_results()
        
        time.sleep(2)

        products = search_page.get_results_data()
        assert len(products) > 0, f"Aucun résultat trouvé pour '{search_term}'"

        prices = [p['price'] for p in products]
        
        products_sorted = sorted(products, key=lambda x: x['price'])
        cheapest = products_sorted[0]
        expensive = products_sorted[-1]
        
        avg_price = sum(prices) / len(prices)

        report = [
            "="*50,
            f"RAPPORT DE RECHERCHE : {search_term.upper()}",
            "="*50,
            f"\nNombre total de résultats trouvés : {len(products)}",
            "\n3 Premiers Produits :",
        ]
        
        for p in products[:3]:
            report.append(f" - {p['name']} ({p['price_display']})")

        report.append("\nStatistiques de prix :")
        report.append(f" - Produit le moins cher : {cheapest['name']} à {cheapest['price_display']}")
        report.append(f" - Produit le plus cher  : {expensive['name']} à {expensive['price_display']}")
        report.append(f" - Prix moyen de la catégorie : ${avg_price:.2f}") # Ajout du prix moyen
        report.append("\n" + "="*50)

        full_report_text = "\n".join(report)
        
        print(full_report_text)

        output_dir = os.path.abspath("output")
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
            
        file_path = os.path.join(output_dir, f"rapport_{search_term}.txt")
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(full_report_text)
            
        print(f"[INFO] Rapport enregistré : {file_path}")

    except Exception as e:
        print(f"Erreur durant le scénario '{search_term}' : {e}")

if __name__ == "__main__":
    try:
        scenarios = ["hammer", "wrench", "pliers"]
        
        for item in scenarios:
            run_scenario(item)
            
    finally:
        driver.quit()
        print("\nTous les scénarios ont été exécutés.")