.. expect: inline literal inside emphasis: '``event_id``' (literal-inside-emphasis)
.. expect: inline literal inside emphasis: '``bold_only``' (literal-inside-emphasis)
.. expect: inline literal inside emphasis: '``italic_id``' (literal-inside-emphasis)
.. expect: inline literal inside emphasis: '``italic_only``' (literal-inside-emphasis)
.. expect: inline literal inside emphasis: '``alpha``' (literal-inside-emphasis)
.. expect: inline literal inside emphasis: '``beta``' (literal-inside-emphasis)
.. expect: inline literal inside emphasis: '``wrapped_bold``' (literal-inside-emphasis)
.. expect: inline literal inside emphasis: '``wrapped_italic``' (literal-inside-emphasis)
.. expect: inline literal inside emphasis: '``multi\nline``' (literal-inside-emphasis)
.. expect: inline literal inside emphasis: '``paren_id``' (literal-inside-emphasis)
.. expect: inline literal inside emphasis: '``bullet_id``' (literal-inside-emphasis)
.. expect: inline literal inside emphasis: '``warn_id``' (literal-inside-emphasis)
.. expect: inline literal inside emphasis: '``triple_id``' (literal-inside-emphasis)
.. expect: inline literal inside emphasis: '``escaped_space``' (literal-inside-emphasis)

Sample
======

.. note:: **``event_id`` deduplication**

Use **``bold_only``** or *``italic_id`` deduplication* or *``italic_only``*.

Multiple in one span: **``alpha`` and ``beta``**.

This paragraph has **bold text that wraps
across lines with ``wrapped_bold`` inside**.

This paragraph has *italic text that wraps
across lines with ``wrapped_italic`` inside*.

Multiline literal: **``multi
line``**.

With surrounding punctuation: (**``paren_id``**).

* **``bullet_id``** in a list item.

.. warning::

   *``warn_id``* inside a warning body.

Nested markers: ***``triple_id``***.

Character-level: prefix\ **``escaped_space``**\ suffix.
