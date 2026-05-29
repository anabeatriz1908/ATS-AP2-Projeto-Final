Feature: Compra de produto

  Scenario: Compra com sucesso
    Given que existe um produto "teclado"
    When eu realizar uma compra do produto "teclado"
    Then a compra deve ser aprovada

  Scenario: Compra sem estoque
    Given que o produto "mouse" está sem estoque
    When eu tentar comprar o produto "mouse"
    Then a compra deve ser recusada por falta de estoque
