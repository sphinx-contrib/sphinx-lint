Sample
======

.. note:: ``event_id`` deduplication

Emphasis inside inline literals is valid: ``**bold**``, ``*italic*``,
``*a`` and ``b*``, ``(*a)`` and ``code`` and ``(b*)``, ``*args`` and
``**kwargs``.

Emphasis and literals side by side: *hello* ``code`` *world*,
**hello** ``code`` **world**, and **hello**\ ``code``\ **world**.

Escaped delimiters: \*``italic``\*, \**``bold``\**, \*\*``bold2``\*\*,
and **``inner\``**.

Escaped strong closing delimiter: **``escaped_end``\**.

Escaped emphasis closing delimiter: *``escaped_end2``\*.

Non-emphasis asterisks: 2 * ``a`` * 3, "*" and ``foo`` and "*",
(*) and ``bar`` and (*), and "**" and ``baz`` and "**".

.. **``in_single_line_comment``**

..
   **``in_multiline_comment``**

.. A comment header
   with *``in_comment_body``* inside.

Literal block example::

   **``in_literal_block``**

::

   *``in_standalone_literal_block``*

.. code-block:: rst

   **``in_code_block``**

.. code:: rst

   *``in_code_directive``*

.. doctest::

   >>> "**``in_doctest``**"

.. raw:: html

   <p>**``in_raw_html``**</p>

Roles and links with asterisks: :math:`a * b` and ``code`` and
:math:`c * d`, `*``link``* <https://example.com>`_,
_`a * b` and ``target`` and _`c * d`, and |a*b| and ``sub`` and |c*d|.

Section with asterisk overline and underline:

*****
``a``
*****

+------------------+------------------+
| *emphasis        | ``literal``      |
| across lines*    |                  |
+------------------+------------------+
