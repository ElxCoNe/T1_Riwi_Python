from data.sales import sales
from utils.colors import red, reset

#Print the top 3 products whit its quantity sales
def top_products():

    counts = []

    for sale in sales:
        title = sale["product"]
        quantity = sale["quantity"]
        counts.append({"title": title, "quantity": quantity})

    counts_ordenation = sorted(counts, key=lambda x: x["quantity"], reverse=True)

    top_3 = counts_ordenation[:3]

    print("\n=== TOP 3 PRODUCTOS MÁS VENDIDOS ===")
    for product in top_3:
        print(f"{product['title']} | {product['quantity']} vendidos")


#Print the total sales for author
def sale_author():
    report = {}

    for sale in sales:
        author = sale["author"]
        quantity = sale["quantity"]

        if author not in report:
            report[author] = 0

        report[author] += quantity
    print("\n=== VENTAS TOTALES POR EL AUTOR ===")
    print(report)
