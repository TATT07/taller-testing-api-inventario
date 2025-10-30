Feature: Gestión de Inventario
  Como responsable del inventario
  Quiero registrar productos en el sistema
  Para poder hacer seguimiento de stock

  Scenario: Crear un producto correctamente
    Given un producto con nombre "Laptop"
    When lo envío a la API
    Then la respuesta debe tener código 201
