Fruit in stock:

* Apple
* Pear
* Plum

A nested list can return to the outer list without another blank line.

* Fruit

  - Apple
  - Pear
* Bread
* Milk

A list can also start in the first item.

* - Apple
  - Pear
  - Plum

A definition list can start with bullets in the definition.

Fruit
   * Apple
   * Pear

A single line is not enough evidence
- even if it starts with a bullet.

Example::

   Fruit in stock:
   * Apple
   * Pear

.. code-block:: text

   Fruit in stock:
   * Apple
   * Pear

.. parsed-literal::

   Fruit in stock:
   * Apple
   * Pear

>>> print("Fruit")
Fruit
* Apple
* Pear
